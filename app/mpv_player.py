"""Portable mpv + yt-dlp launcher with Windows named-pipe progress tracking."""

from __future__ import annotations

import ctypes
import ctypes.wintypes as wintypes
import json
import os
import subprocess
import threading
import time
from pathlib import Path
from typing import Callable

from db import FocusDatabase


_GENERIC_READ = 0x80000000
_GENERIC_WRITE = 0x40000000
_OPEN_EXISTING = 3
_INVALID_HANDLE_VALUE = ctypes.c_void_p(-1).value


def _query_mpv_ipc(pipe_name: str, command: list[object]) -> dict | None:
    """Send one JSON IPC command to mpv over a Windows named pipe."""
    kernel32 = ctypes.windll.kernel32
    kernel32.CreateFileW.restype = wintypes.HANDLE
    handle = kernel32.CreateFileW(
        pipe_name,
        _GENERIC_READ | _GENERIC_WRITE,
        0,
        None,
        _OPEN_EXISTING,
        0,
        None,
    )
    if handle == _INVALID_HANDLE_VALUE or handle is None:
        return None

    try:
        payload = (json.dumps({"command": command}) + "\n").encode("utf-8")
        written = wintypes.DWORD(0)
        ok = kernel32.WriteFile(handle, payload, len(payload), ctypes.byref(written), None)
        if not ok:
            return None

        buf = ctypes.create_string_buffer(4096)
        read_bytes = wintypes.DWORD(0)
        ok = kernel32.ReadFile(handle, buf, 4095, ctypes.byref(read_bytes), None)
        if not ok or read_bytes.value <= 0:
            return None

        raw = buf.raw[: read_bytes.value].decode("utf-8", errors="ignore")
        for line in raw.splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                msg = json.loads(line)
                if "error" in msg:
                    return msg
            except json.JSONDecodeError:
                continue
        return None
    finally:
        kernel32.CloseHandle(handle)


class MpvLauncher:
    """Manages launching portable mpv for ad-free playback and saving resume progress."""

    def __init__(self, root_dir: Path, db: FocusDatabase) -> None:
        self.root_dir = root_dir
        self.db = db
        self._lock = threading.Lock()
        self._proc: subprocess.Popen[bytes] | None = None
        self._stop_event = threading.Event()
        self._monitor_thread: threading.Thread | None = None

    def find_mpv_exe(self) -> Path | None:
        """Locate mpv.exe inside the portable desktop folder."""
        direct = self.root_dir / "mpv" / "mpv.exe"
        if direct.is_file():
            return direct
        mpv_dir = self.root_dir / "mpv"
        if mpv_dir.is_dir():
            for match in mpv_dir.rglob("mpv.exe"):
                return match
        return None

    def find_ytdlp_exe(self) -> Path | None:
        """Locate yt-dlp.exe inside the local .venv."""
        candidate = self.root_dir / ".venv" / "Scripts" / "yt-dlp.exe"
        return candidate if candidate.is_file() else None

    def is_available(self) -> bool:
        """Return True if portable mpv.exe is installed."""
        return self.find_mpv_exe() is not None

    def stop_current(self) -> None:
        """Terminate any active mpv instance cleanly."""
        self._stop_event.set()
        with self._lock:
            proc = self._proc
            self._proc = None
        if proc and proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=3)
            except subprocess.TimeoutExpired:
                proc.kill()

    def play_video(
        self,
        video_id: str,
        title: str = "",
        channel: str = "",
        start_sec: float = 0.0,
        max_height: int = 1080,
        on_progress_saved: Callable[[], None] | None = None,
    ) -> dict[str, str | bool]:
        """Launch mpv for the given YouTube video ID at start_sec."""
        mpv_exe = self.find_mpv_exe()
        if not mpv_exe:
            return {"ok": False, "error": "Portable mpv.exe not found in app folder."}

        vid = (video_id or "").strip()
        if not vid:
            return {"ok": False, "error": "Missing video ID."}

        self.stop_current()

        if start_sec <= 0:
            saved = self.db.get_progress(vid)
            if saved and float(saved.get("position_sec", 0)) > 5:
                dur = float(saved.get("duration_sec", 0))
                pos = float(saved.get("position_sec", 0))
                if dur <= 0 or pos < dur * 0.96:
                    start_sec = pos

        url = f"https://www.youtube.com/watch?v={vid}"
        pipe_name = rf"\\.\pipe\yt_focus_mpv_{os.getpid()}_{int(time.time() * 1000)}"
        ytdlp_exe = self.find_ytdlp_exe()

        cmd = [
            str(mpv_exe),
            url,
            f"--input-ipc-server={pipe_name}",
            "--force-window=immediate",
            "--hwdec=auto-safe",
            "--osc=yes",
            "--keep-open=no",
            f"--ytdl-format=bestvideo[height<={int(max_height)}]+bestaudio/best[height<={int(max_height)}]",
        ]

        if ytdlp_exe:
            cmd.append(f"--script-opts=ytdl_hook-ytdl_path={ytdlp_exe}")
        if start_sec >= 2:
            cmd.append(f"--start={int(start_sec)}")
        if title:
            cmd.append(f"--force-media-title={title}")

        creation_flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
        proc = subprocess.Popen(cmd, creationflags=creation_flags)

        self._stop_event = threading.Event()
        with self._lock:
            self._proc = proc

        self.db.upsert_progress(
            video_id=vid,
            title=title,
            channel=channel,
            position_sec=start_sec,
            duration_sec=0.0,
            source="mpv",
        )

        self._monitor_thread = threading.Thread(
            target=self._monitor_loop,
            args=(proc, pipe_name, vid, title, channel, self._stop_event, on_progress_saved),
            daemon=True,
        )
        self._monitor_thread.start()
        return {"ok": True}

    def _monitor_loop(
        self,
        proc: subprocess.Popen[bytes],
        pipe_name: str,
        video_id: str,
        title: str,
        channel: str,
        stop_event: threading.Event,
        on_progress_saved: Callable[[], None] | None,
    ) -> None:
        last_pos = 0.0
        last_dur = 0.0
        resolved_title = title

        # Wait briefly for mpv to create the IPC pipe
        for _ in range(25):
            if stop_event.is_set() or proc.poll() is not None:
                return
            if _query_mpv_ipc(pipe_name, ["get_property", "pid"]) is not None:
                break
            time.sleep(0.3)

        while not stop_event.is_set() and proc.poll() is None:
            pos_resp = _query_mpv_ipc(pipe_name, ["get_property", "time-pos"])
            dur_resp = _query_mpv_ipc(pipe_name, ["get_property", "duration"])

            if not resolved_title:
                title_resp = _query_mpv_ipc(pipe_name, ["get_property", "media-title"])
                if title_resp and title_resp.get("error") == "success":
                    t_val = str(title_resp.get("data") or "").strip()
                    if t_val and not t_val.startswith("watch?v="):
                        resolved_title = t_val

            pos = (
                float(pos_resp["data"])
                if pos_resp and pos_resp.get("error") == "success" and pos_resp.get("data") is not None
                else last_pos
            )
            dur = (
                float(dur_resp["data"])
                if dur_resp and dur_resp.get("error") == "success" and dur_resp.get("data") is not None
                else last_dur
            )

            if pos > 0 or dur > 0:
                last_pos = pos
                last_dur = dur
                self.db.upsert_progress(
                    video_id=video_id,
                    title=resolved_title,
                    channel=channel,
                    position_sec=pos,
                    duration_sec=dur,
                    source="mpv",
                )

            stop_event.wait(3.0)

        if last_pos > 0:
            self.db.upsert_progress(
                video_id=video_id,
                title=resolved_title,
                channel=channel,
                position_sec=last_pos,
                duration_sec=last_dur,
                source="mpv",
            )
            if on_progress_saved:
                try:
                    on_progress_saved()
                except Exception:
                    pass
