# YT Focus

A lightweight, distraction-free personal YouTube viewer for Windows built with Python, Edge WebView2 (`pywebview`), `yt-dlp`, and `mpv`.

## Features
- **Search-first launchpad** instead of YouTube's algorithmic Home feed.
- **No social clutter:** hides Shorts, comments, live chat, recommendation sidebars, notification bell, and upload buttons.
- **Two playback modes:**
  - **WebView (Account Sync):** signs into your Google account so Watch History and cross-device resume sync natively.
  - **mpv (Ad-Free):** streams videos directly via `yt-dlp` + `mpv` with zero ads and saves local resume timestamps.
- **Continue Watching:** SQLite-backed local timestamp tracking across both WebView and `mpv`.

## Setup on Windows
1. Create a virtual environment and install Python dependencies:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```
2. *(Optional for ad-free mode)* Download portable Windows `mpv` (`mpv.exe`) into an `mpv\` subfolder in the project root.
3. Run `YT Focus.vbs` (no console window) or `YT Focus.bat`.
