"""SQLite persistence for local watch progress, resume timestamps, and settings."""

from __future__ import annotations

from contextlib import contextmanager
import sqlite3
import threading
import time
from pathlib import Path
from typing import Any, Iterator


class FocusDatabase:
    """Thread-safe SQLite store for YT Focus history and user preferences."""

    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = threading.Lock()
        self._init_schema()

    @contextmanager
    def _connect(self) -> Iterator[sqlite3.Connection]:
        conn = sqlite3.connect(self.db_path, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
        finally:
            conn.close()

    def _init_schema(self) -> None:
        with self._lock, self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS watch_history (
                    video_id TEXT PRIMARY KEY,
                    title TEXT NOT NULL DEFAULT '',
                    channel TEXT NOT NULL DEFAULT '',
                    thumbnail_url TEXT NOT NULL DEFAULT '',
                    position_sec REAL NOT NULL DEFAULT 0,
                    duration_sec REAL NOT NULL DEFAULT 0,
                    last_watched_at INTEGER NOT NULL,
                    source TEXT NOT NULL DEFAULT 'webview'
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS settings (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL
                )
                """
            )
            conn.commit()

    def upsert_progress(
        self,
        video_id: str,
        title: str = "",
        channel: str = "",
        position_sec: float = 0.0,
        duration_sec: float = 0.0,
        source: str = "webview",
        thumbnail_url: str = "",
    ) -> None:
        """Save or update playback progress for a video."""
        vid = (video_id or "").strip()
        if not vid:
            return

        pos = max(0.0, float(position_sec or 0.0))
        dur = max(0.0, float(duration_sec or 0.0))
        thumb = thumbnail_url or f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg"
        now = int(time.time())

        with self._lock, self._connect() as conn:
            existing = conn.execute(
                "SELECT title, channel, duration_sec FROM watch_history WHERE video_id = ?",
                (vid,),
            ).fetchone()

            final_title = (title or "").strip() or (existing["title"] if existing else "Untitled Video")
            final_channel = (channel or "").strip() or (existing["channel"] if existing else "")
            final_dur = dur if dur > 0 else (float(existing["duration_sec"]) if existing else 0.0)

            conn.execute(
                """
                INSERT INTO watch_history (
                    video_id, title, channel, thumbnail_url,
                    position_sec, duration_sec, last_watched_at, source
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(video_id) DO UPDATE SET
                    title = excluded.title,
                    channel = CASE
                        WHEN excluded.channel != '' THEN excluded.channel
                        ELSE watch_history.channel
                    END,
                    thumbnail_url = excluded.thumbnail_url,
                    position_sec = excluded.position_sec,
                    duration_sec = CASE
                        WHEN excluded.duration_sec > 0 THEN excluded.duration_sec
                        ELSE watch_history.duration_sec
                    END,
                    last_watched_at = excluded.last_watched_at,
                    source = excluded.source
                """,
                (vid, final_title, final_channel, thumb, pos, final_dur, now, source),
            )
            conn.commit()

    def get_progress(self, video_id: str) -> dict[str, Any] | None:
        """Return saved progress record for a video, if any."""
        vid = (video_id or "").strip()
        if not vid:
            return None
        with self._lock, self._connect() as conn:
            row = conn.execute(
                "SELECT * FROM watch_history WHERE video_id = ?",
                (vid,),
            ).fetchone()
            return dict(row) if row else None

    def get_continue_watching(self, limit: int = 24) -> list[dict[str, Any]]:
        """Return recently watched videos ordered by most recent."""
        with self._lock, self._connect() as conn:
            rows = conn.execute(
                """
                SELECT video_id, title, channel, thumbnail_url,
                       position_sec, duration_sec, last_watched_at, source
                FROM watch_history
                ORDER BY last_watched_at DESC
                LIMIT ?
                """,
                (int(limit),),
            ).fetchall()
            return [dict(r) for r in rows]

    def remove_history_item(self, video_id: str) -> None:
        """Delete one entry from local watch history."""
        with self._lock, self._connect() as conn:
            conn.execute("DELETE FROM watch_history WHERE video_id = ?", (video_id,))
            conn.commit()

    def clear_history(self) -> None:
        """Clear all local watch history."""
        with self._lock, self._connect() as conn:
            conn.execute("DELETE FROM watch_history")
            conn.commit()

    def get_setting(self, key: str, default: str = "") -> str:
        """Get a persistent string setting."""
        with self._lock, self._connect() as conn:
            row = conn.execute(
                "SELECT value FROM settings WHERE key = ?",
                (key,),
            ).fetchone()
            return row["value"] if row else default

    def set_setting(self, key: str, value: str) -> None:
        """Store a persistent string setting."""
        with self._lock, self._connect() as conn:
            conn.execute(
                """
                INSERT INTO settings (key, value) VALUES (?, ?)
                ON CONFLICT(key) DO UPDATE SET value = excluded.value
                """,
                (key, str(value)),
            )
            conn.commit()
