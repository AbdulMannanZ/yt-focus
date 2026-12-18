"""YT Focus — Lightweight personal distraction-free YouTube viewer for Windows."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

import webview

APP_DIR = Path(__file__).resolve().parent
ROOT_DIR = APP_DIR.parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from db import FocusDatabase
from focus_ui import FOCUS_CSS, FOCUS_JS
from mpv_player import MpvLauncher


class FocusApi:
    """Bridge exposed to WebView JavaScript as window.pywebview.api."""

    def __init__(self, db: FocusDatabase, mpv: MpvLauncher) -> None:
        self.db = db
        self.mpv = mpv
        self._window: webview.Window | None = None

    def attach_window(self, window: webview.Window) -> None:
        self._window = window

    def get_config(self) -> dict[str, Any]:
        default_player = self.db.get_setting("default_player", "webview")
        if default_player not in ("webview", "mpv"):
            default_player = "webview"
        if default_player == "mpv" and not self.mpv.is_available():
            default_player = "webview"
        return {
            "mpv_available": self.mpv.is_available(),
            "default_player": default_player,
        }

    def set_default_player(self, mode: str) -> dict[str, Any]:
        clean = "mpv" if mode == "mpv" and self.mpv.is_available() else "webview"
        self.db.set_setting("default_player", clean)
        return {"default_player": clean}

    def save_progress(
        self,
        video_id: str,
        title: str = "",
        channel: str = "",
        position_sec: float = 0.0,
        duration_sec: float = 0.0,
        source: str = "webview",
    ) -> dict[str, bool]:
        self.db.upsert_progress(
            video_id=video_id,
            title=title,
            channel=channel,
            position_sec=position_sec,
            duration_sec=duration_sec,
            source=source,
        )
        return {"ok": True}

    def get_continue_watching(self, limit: int = 24) -> list[dict[str, Any]]:
        return self.db.get_continue_watching(limit=limit)

    def remove_history_item(self, video_id: str) -> dict[str, bool]:
        self.db.remove_history_item(video_id)
        return {"ok": True}

    def play_in_mpv(
        self,
        video_id: str,
        title: str = "",
        channel: str = "",
        start_sec: float = 0.0,
    ) -> dict[str, Any]:
        def _refresh_ui() -> None:
            if self._window:
                try:
                    self._window.evaluate_js(
                        "if (window.__ytFocusSyncRoute) window.__ytFocusSyncRoute();"
                    )
                except Exception:
                    pass

        return self.mpv.play_video(
            video_id=video_id,
            title=title,
            channel=channel,
            start_sec=start_sec,
            on_progress_saved=_refresh_ui,
        )


def _inject_focus_script(window: webview.Window) -> None:
    try:
        current_url = window.get_current_url() or ""
    except Exception:
        current_url = ""

    if "youtube.com" not in current_url:
        return

    css_literal = json.dumps(FOCUS_CSS)
    bootstrap = f"window.__YT_FOCUS_CSS = {css_literal};\n{FOCUS_JS}"
    try:
        window.evaluate_js(bootstrap)
    except Exception:
        pass


def main() -> None:
    data_dir = ROOT_DIR / "data"
    profile_dir = data_dir / "webview_profile"
    profile_dir.mkdir(parents=True, exist_ok=True)

    db = FocusDatabase(data_dir / "yt_focus.db")
    mpv = MpvLauncher(ROOT_DIR, db)
    api = FocusApi(db, mpv)

    window = webview.create_window(
        title="YT Focus",
        url="https://www.youtube.com/",
        js_api=api,
        width=1280,
        height=820,
        min_size=(900, 600),
        background_color="#0f0f12",
        text_select=True,
    )
    api.attach_window(window)

    window.events.loaded += lambda: _inject_focus_script(window)
    window.events.closed += lambda: mpv.stop_current()

    webview.start(
        gui="edgechromium",
        private_mode=False,
        storage_path=str(profile_dir),
    )


if __name__ == "__main__":
    main()
