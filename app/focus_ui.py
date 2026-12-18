"""Distraction-free CSS and Trusted-Types-safe JS injected into YouTube WebView."""

FOCUS_CSS = r"""
/* === YT FOCUS: DISTRACTION-FREE PERSONAL VIDEO PLAYER === */

/* Offset YouTube masthead and app below the 44px Focus Bar */
ytd-masthead#masthead {
    top: 44px !important;
}
ytd-app {
    margin-top: 44px !important;
}

/* Hide YouTube's algorithmic Home feed completely */
ytd-browse[page-subtype="home"] #contents,
ytd-browse[page-subtype="home"] #chips-wrapper,
ytd-browse[page-subtype="home"] ytd-feed-filter-chip-bar-renderer,
ytd-browse[page-subtype="home"] tp-yt-app-header {
    display: none !important;
}

/* Hide Shorts everywhere */
ytd-reel-shelf-renderer,
ytd-rich-shelf-renderer[is-shorts],
ytd-guide-entry-renderer:has(a[title="Shorts"]),
ytd-mini-guide-entry-renderer:has(a[title="Shorts"]),
ytd-video-renderer:has(a[href^="/shorts/"]),
ytd-rich-item-renderer:has(a[href^="/shorts/"]),
ytd-grid-video-renderer:has(a[href^="/shorts/"]),
ytd-compact-video-renderer:has(a[href^="/shorts/"]),
ytm-shorts-lockup-view-model,
ytm-shorts-lockup-view-model-v2,
ytd-reel-item-renderer,
grid-shelf-view-model:has(a[href^="/shorts/"]) {
    display: none !important;
}

/* Hide social media clutter on /watch */
ytd-watch-flexy #secondary,
ytd-watch-flexy #related,
ytd-watch-flexy #comments,
ytd-comments#comments,
ytd-watch-flexy #chat,
ytd-live-chat-frame,
ytd-merch-shelf-renderer,
#donation-shelf,
.ytp-ce-element,
.ytp-endscreen-content,
.ytp-pause-overlay {
    display: none !important;
}

/* Hide notification bell & create/upload social buttons */
ytd-notification-topbar-button-renderer,
#buttons ytd-topbar-menu-button-renderer:has(button[aria-label*="Create"]),
ytd-button-renderer:has(a[href*="/upload"]),
ytd-ad-slot-renderer,
ytd-banner-promo-renderer,
ytd-statement-banner-renderer,
#masthead-ad {
    display: none !important;
}

/* Center the video player cleanly when sidebar is hidden */
ytd-watch-flexy #columns {
    justify-content: center !important;
}
ytd-watch-flexy #primary {
    max-width: 1220px !important;
    width: 100% !important;
    margin: 0 auto !important;
    padding-right: 24px !important;
}
ytd-watch-flexy[theater] #primary {
    max-width: 100% !important;
    padding-right: 0 !important;
}

/* === YT FOCUS TOP BAR === */
#ytf-topbar {
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    height: 44px;
    background: #121216;
    border-bottom: 1px solid #27272e;
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 14px;
    gap: 10px;
    z-index: 99999;
    font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
    color: #f1f1f4;
    box-sizing: border-box;
}

#ytf-topbar * {
    box-sizing: border-box;
}

.ytf-group {
    display: flex;
    align-items: center;
    gap: 6px;
}

.ytf-btn {
    background: #1d1d24;
    color: #e4e4ec;
    border: 1px solid #2e2e38;
    border-radius: 7px;
    padding: 5px 10px;
    font-size: 12.5px;
    font-weight: 500;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 5px;
    white-space: nowrap;
    transition: background 0.14s, border-color 0.14s;
}
.ytf-btn:hover {
    background: #282832;
    border-color: #424252;
}
.ytf-btn-brand {
    background: #2563eb;
    border-color: #3b82f6;
    color: #ffffff;
    font-weight: 600;
}
.ytf-btn-brand:hover {
    background: #1d4ed8;
}
.ytf-btn-mpv {
    background: #0f766e;
    border-color: #14b8a6;
    color: #ffffff;
    font-weight: 600;
}
.ytf-btn-mpv:hover {
    background: #0d9488;
}
.ytf-btn-accent {
    background: #7c3aed;
    border-color: #8b5cf6;
    color: #ffffff;
    font-weight: 600;
}
.ytf-btn-accent:hover {
    background: #6d28d9;
}

#ytf-top-search {
    background: #1a1a20;
    color: #f4f4f6;
    border: 1px solid #2f2f3a;
    border-radius: 7px;
    padding: 5px 11px;
    font-size: 13px;
    width: 240px;
    outline: none;
}
#ytf-top-search:focus {
    border-color: #3b82f6;
}

/* === YT FOCUS LAUNCHPAD (HOME) === */
#ytf-launchpad {
    position: fixed;
    top: 44px;
    left: 0;
    right: 0;
    bottom: 0;
    background: #0f0f12;
    color: #f1f1f4;
    z-index: 95000;
    overflow-y: auto;
    padding: 36px 28px 60px;
    font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
    display: none;
}
#ytf-launchpad.ytf-open {
    display: block;
}

.ytf-hub-inner {
    max-width: 1060px;
    margin: 0 auto;
}

.ytf-hero {
    text-align: center;
    margin-bottom: 34px;
}
.ytf-hero h1 {
    font-size: 28px;
    font-weight: 700;
    margin: 0 0 6px;
    letter-spacing: -0.02em;
    color: #ffffff;
}
.ytf-hero p {
    font-size: 14px;
    color: #9ca3af;
    margin: 0 0 22px;
}

.ytf-search-wrap {
    display: flex;
    max-width: 640px;
    margin: 0 auto 18px;
    gap: 8px;
}
.ytf-search-input {
    flex: 1;
    background: #18181f;
    border: 1px solid #30303c;
    border-radius: 10px;
    padding: 12px 16px;
    font-size: 15px;
    color: #ffffff;
    outline: none;
}
.ytf-search-input:focus {
    border-color: #3b82f6;
    box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.18);
}
.ytf-search-submit {
    background: #2563eb;
    color: #ffffff;
    border: none;
    border-radius: 10px;
    padding: 0 20px;
    font-size: 14px;
    font-weight: 600;
    cursor: pointer;
}
.ytf-search-submit:hover {
    background: #1d4ed8;
}

.ytf-quick-links {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 10px;
}

.ytf-section-hdr {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin: 26px 0 14px;
    border-bottom: 1px solid #22222a;
    padding-bottom: 8px;
}
.ytf-section-hdr h2 {
    font-size: 17px;
    font-weight: 600;
    margin: 0;
    color: #f4f4f6;
}

.ytf-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(245px, 1fr));
    gap: 16px;
}

.ytf-card {
    background: #17171d;
    border: 1px solid #262630;
    border-radius: 11px;
    overflow: hidden;
    display: flex;
    flex-direction: column;
    transition: transform 0.14s, border-color 0.14s;
}
.ytf-card:hover {
    transform: translateY(-2px);
    border-color: #3f3f52;
}

.ytf-thumb-wrap {
    position: relative;
    width: 100%;
    aspect-ratio: 16 / 9;
    background: #0a0a0d;
    cursor: pointer;
    overflow: hidden;
}
.ytf-thumb-wrap img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
}
.ytf-time-badge {
    position: absolute;
    right: 7px;
    bottom: 9px;
    background: rgba(10, 10, 14, 0.88);
    color: #ffffff;
    font-size: 11px;
    font-weight: 600;
    padding: 2px 6px;
    border-radius: 4px;
}
.ytf-prog-track {
    position: absolute;
    left: 0;
    right: 0;
    bottom: 0;
    height: 4px;
    background: rgba(255, 255, 255, 0.18);
}
.ytf-prog-fill {
    height: 100%;
    background: #ef4444;
}

.ytf-card-body {
    padding: 10px 12px 12px;
    display: flex;
    flex-direction: column;
    gap: 6px;
    flex: 1;
}
.ytf-card-title {
    font-size: 13.5px;
    font-weight: 600;
    color: #f3f4f6;
    line-height: 1.35;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
    cursor: pointer;
}
.ytf-card-meta {
    font-size: 12px;
    color: #9ca3af;
}
.ytf-card-actions {
    margin-top: auto;
    padding-top: 6px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 6px;
}

/* === CONTINUE WATCHING DRAWER === */
#ytf-drawer {
    position: fixed;
    top: 44px;
    right: 0;
    width: 410px;
    max-width: 92vw;
    bottom: 0;
    background: #14141a;
    border-left: 1px solid #2b2b36;
    z-index: 98000;
    display: none;
    flex-direction: column;
    font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
    color: #f1f1f4;
    box-shadow: -8px 0 28px rgba(0, 0, 0, 0.55);
}
#ytf-drawer.ytf-open {
    display: flex;
}
.ytf-drawer-hdr {
    padding: 14px 16px;
    border-bottom: 1px solid #262630;
    display: flex;
    align-items: center;
    justify-content: space-between;
}
.ytf-drawer-list {
    flex: 1;
    overflow-y: auto;
    padding: 12px 14px;
    display: flex;
    flex-direction: column;
    gap: 10px;
}
.ytf-drawer-item {
    display: flex;
    gap: 10px;
    background: #1b1b23;
    border: 1px solid #292935;
    border-radius: 9px;
    padding: 8px;
}
.ytf-drawer-thumb {
    width: 120px;
    min-width: 120px;
    aspect-ratio: 16 / 9;
    border-radius: 6px;
    overflow: hidden;
    position: relative;
    background: #09090c;
    cursor: pointer;
}
.ytf-drawer-thumb img {
    width: 100%;
    height: 100%;
    object-fit: cover;
}
.ytf-drawer-info {
    flex: 1;
    min-width: 0;
    display: flex;
    flex-direction: column;
    gap: 4px;
}

/* Search result mpv inline button */
.ytf-result-mpv-btn {
    margin-left: 8px;
    background: #0f766e;
    color: #ffffff;
    border: none;
    border-radius: 5px;
    padding: 3px 8px;
    font-size: 11.5px;
    font-weight: 600;
    cursor: pointer;
    vertical-align: middle;
}
.ytf-result-mpv-btn:hover {
    background: #0d9488;
}

.ytf-empty {
    color: #8b8d98;
    font-size: 13.5px;
    padding: 20px 0;
    text-align: center;
}

/* === SHORTS BLOCK NOTICE === */
#ytf-shorts-block {
    position: fixed;
    top: 44px;
    left: 0;
    right: 0;
    bottom: 0;
    background: #0f0f12;
    color: #f1f1f4;
    z-index: 96000;
    display: none;
    align-items: center;
    justify-content: center;
    flex-direction: column;
    gap: 14px;
    font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
}
#ytf-shorts-block.ytf-open {
    display: flex;
}
"""

FOCUS_JS = r"""
(() => {
    if (location.hostname !== 'www.youtube.com' && location.hostname !== 'youtube.com') {
        return;
    }
    if (window.__ytFocusInstalled) {
        if (typeof window.__ytFocusSyncRoute === 'function') {
            window.__ytFocusSyncRoute();
        }
        return;
    }
    window.__ytFocusInstalled = true;

    let defaultPlayer = 'webview';
    let mpvAvailable = false;
    let lastSavedAt = 0;
    let lastSavedVid = '';

    function el(tag, attrs, children) {
        const node = document.createElement(tag);
        if (attrs) {
            for (const [k, v] of Object.entries(attrs)) {
                if (k === 'className') node.className = v;
                else if (k === 'text') node.textContent = v;
                else if (k.startsWith('on') && typeof v === 'function') {
                    node.addEventListener(k.slice(2).toLowerCase(), v);
                } else if (v !== undefined && v !== null) {
                    node.setAttribute(k, String(v));
                }
            }
        }
        if (children) {
            for (const child of children) {
                if (child) node.appendChild(child);
            }
        }
        return node;
    }

    function fmtTime(sec) {
        sec = Math.max(0, Math.floor(sec || 0));
        const h = Math.floor(sec / 3600);
        const m = Math.floor((sec % 3600) / 60);
        const s = sec % 60;
        const pad = (n) => (n < 10 ? '0' + n : String(n));
        return h > 0 ? `${h}:${pad(m)}:${pad(s)}` : `${m}:${pad(s)}`;
    }

    function getVideoIdFromUrl(urlStr) {
        try {
            const u = new URL(urlStr, location.origin);
            if (u.pathname === '/watch') return u.searchParams.get('v') || '';
            if (u.pathname.startsWith('/shorts/')) return u.pathname.split('/')[2] || '';
        } catch (e) {}
        return '';
    }

    function isSignedIn() {
        return Boolean(document.querySelector('#avatar-btn'));
    }

    function ensureStyle() {
        let styleEl = document.getElementById('yt-focus-style');
        if (!styleEl) {
            styleEl = document.createElement('style');
            styleEl.id = 'yt-focus-style';
            styleEl.textContent = window.__YT_FOCUS_CSS || '';
            (document.head || document.documentElement).appendChild(styleEl);
        }
    }

    function navigateSearch(query) {
        const q = (query || '').trim();
        if (!q) return;
        location.href = 'https://www.youtube.com/results?search_query=' + encodeURIComponent(q);
    }

    function openVideo(videoId, startSec, title, channel, forceMode) {
        const mode = forceMode || defaultPlayer;
        if (mode === 'mpv' && mpvAvailable && window.pywebview && window.pywebview.api) {
            const v = document.querySelector('video');
            if (v && !v.paused) v.pause();
            window.pywebview.api.play_in_mpv(videoId, title || '', channel || '', startSec || 0);
            return;
        }
        let target = 'https://www.youtube.com/watch?v=' + encodeURIComponent(videoId);
        if (startSec && startSec >= 3) {
            target += '&t=' + Math.floor(startSec) + 's';
        }
        location.href = target;
    }

    function watchCurrentInMpv() {
        const vid = getVideoIdFromUrl(location.href);
        if (!vid || !window.pywebview || !window.pywebview.api) return;
        const v = document.querySelector('video');
        const pos = v ? Math.floor(v.currentTime || 0) : 0;
        const dur = v ? Math.floor(v.duration || 0) : 0;
        if (v && !v.paused) v.pause();
        const titleEl = document.querySelector('ytd-watch-metadata h1 yt-formatted-string, #title h1 yt-formatted-string');
        const chanEl = document.querySelector('ytd-watch-metadata ytd-channel-name a, #owner ytd-channel-name a');
        const title = titleEl ? titleEl.textContent.trim() : document.title.replace(/ - YouTube$/, '');
        const channel = chanEl ? chanEl.textContent.trim() : '';
        if (pos > 0) {
            window.pywebview.api.save_progress(vid, title, channel, pos, dur, 'webview');
        }
        window.pywebview.api.play_in_mpv(vid, title, channel, pos);
    }

    function updateModeLabels() {
        const modeBtn = document.getElementById('ytf-mode-btn');
        if (modeBtn) {
            if (!mpvAvailable) {
                modeBtn.textContent = 'Player: WebView (Sync)';
                modeBtn.className = 'ytf-btn';
            } else if (defaultPlayer === 'mpv') {
                modeBtn.textContent = 'Default: mpv (Ad-Free)';
                modeBtn.className = 'ytf-btn ytf-btn-mpv';
            } else {
                modeBtn.textContent = 'Default: WebView (Sync)';
                modeBtn.className = 'ytf-btn';
            }
        }
        const mpvWatchBtn = document.getElementById('ytf-watch-mpv-btn');
        if (mpvWatchBtn) {
            const onWatch = location.pathname === '/watch' && Boolean(getVideoIdFromUrl(location.href));
            mpvWatchBtn.style.display = (onWatch && mpvAvailable) ? 'inline-flex' : 'none';
        }
        const acctBtn = document.getElementById('ytf-acct-btn');
        if (acctBtn) {
            acctBtn.textContent = isSignedIn() ? 'Account: Signed In' : 'Sign In';
        }
    }

    async function toggleDefaultMode() {
        if (!mpvAvailable) return;
        defaultPlayer = (defaultPlayer === 'webview') ? 'mpv' : 'webview';
        if (window.pywebview && window.pywebview.api) {
            await window.pywebview.api.set_default_player(defaultPlayer);
        }
        updateModeLabels();
    }

    function buildCard(item, compact) {
        const pos = Number(item.position_sec || 0);
        const dur = Number(item.duration_sec || 0);
        const pct = dur > 0 ? Math.min(100, Math.max(0, (pos / dur) * 100)) : 0;
        const badgeText = dur > 0 ? `${fmtTime(pos)} / ${fmtTime(dur)}` : (pos > 0 ? `Resume ${fmtTime(pos)}` : 'Watch');

        const thumbImg = el('img', {
            src: item.thumbnail_url || `https://i.ytimg.com/vi/${item.video_id}/hqdefault.jpg`,
            alt: item.title || 'Video'
        });

        const thumbWrap = el('div', {
            className: compact ? 'ytf-drawer-thumb' : 'ytf-thumb-wrap',
            onClick: () => openVideo(item.video_id, pos, item.title, item.channel)
        }, [
            thumbImg,
            el('span', { className: 'ytf-time-badge', text: badgeText }),
            el('div', { className: 'ytf-prog-track' }, [
                el('div', { className: 'ytf-prog-fill', style: `width: ${pct.toFixed(1)}%` })
            ])
        ]);

        const removeBtn = el('button', {
            className: 'ytf-btn',
            title: 'Remove from Continue Watching',
            text: '×',
            onClick: async (e) => {
                e.stopPropagation();
                if (window.pywebview && window.pywebview.api) {
                    await window.pywebview.api.remove_history_item(item.video_id);
                    refreshContinueWatching();
                }
            }
        });

        const mpvBtn = mpvAvailable ? el('button', {
            className: 'ytf-btn ytf-btn-mpv',
            text: 'Ad-Free mpv',
            onClick: (e) => {
                e.stopPropagation();
                openVideo(item.video_id, pos, item.title, item.channel, 'mpv');
            }
        }) : null;

        const webBtn = el('button', {
            className: 'ytf-btn',
            text: 'Resume',
            onClick: (e) => {
                e.stopPropagation();
                openVideo(item.video_id, pos, item.title, item.channel, 'webview');
            }
        });

        if (compact) {
            return el('div', { className: 'ytf-drawer-item' }, [
                thumbWrap,
                el('div', { className: 'ytf-drawer-info' }, [
                    el('div', {
                        className: 'ytf-card-title',
                        text: item.title || item.video_id,
                        onClick: () => openVideo(item.video_id, pos, item.title, item.channel)
                    }),
                    el('div', { className: 'ytf-card-meta', text: item.channel || item.source || '' }),
                    el('div', { className: 'ytf-card-actions' }, [webBtn, mpvBtn, removeBtn])
                ])
            ]);
        }

        return el('div', { className: 'ytf-card' }, [
            thumbWrap,
            el('div', { className: 'ytf-card-body' }, [
                el('div', {
                    className: 'ytf-card-title',
                    text: item.title || item.video_id,
                    onClick: () => openVideo(item.video_id, pos, item.title, item.channel)
                }),
                el('div', { className: 'ytf-card-meta', text: item.channel || '' }),
                el('div', { className: 'ytf-card-actions' }, [
                    el('div', { className: 'ytf-group' }, [webBtn, mpvBtn]),
                    removeBtn
                ])
            ])
        ]);
    }

    async function refreshContinueWatching() {
        if (!window.pywebview || !window.pywebview.api) return;
        let items = [];
        try {
            items = await window.pywebview.api.get_continue_watching();
        } catch (e) {
            return;
        }

        const hubGrid = document.getElementById('ytf-hub-grid');
        if (hubGrid) {
            hubGrid.replaceChildren();
            if (!items || items.length === 0) {
                hubGrid.appendChild(el('div', {
                    className: 'ytf-empty',
                    text: 'No videos watched yet. Search for a video above to start watching.'
                }));
            } else {
                for (const item of items) {
                    hubGrid.appendChild(buildCard(item, false));
                }
            }
        }

        const drawerList = document.getElementById('ytf-drawer-list');
        if (drawerList) {
            drawerList.replaceChildren();
            if (!items || items.length === 0) {
                drawerList.appendChild(el('div', {
                    className: 'ytf-empty',
                    text: 'No saved playback positions yet.'
                }));
            } else {
                for (const item of items) {
                    drawerList.appendChild(buildCard(item, true));
                }
            }
        }
    }

    function toggleDrawer(forceOpen) {
        const drawer = document.getElementById('ytf-drawer');
        if (!drawer) return;
        const open = (typeof forceOpen === 'boolean') ? forceOpen : !drawer.classList.contains('ytf-open');
        drawer.classList.toggle('ytf-open', open);
        if (open) refreshContinueWatching();
    }

    function ensureUI() {
        ensureStyle();
        if (!document.body) return;

        if (!document.getElementById('ytf-topbar')) {
            const topSearch = el('input', {
                id: 'ytf-top-search',
                type: 'text',
                placeholder: 'Search YouTube...',
                onKeydown: (e) => {
                    if (e.key === 'Enter') navigateSearch(topSearch.value);
                }
            });

            const bar = el('div', { id: 'ytf-topbar' }, [
                el('div', { className: 'ytf-group' }, [
                    el('button', {
                        className: 'ytf-btn ytf-btn-brand',
                        text: 'YT Focus',
                        onClick: () => { location.href = 'https://www.youtube.com/'; }
                    }),
                    el('button', {
                        className: 'ytf-btn',
                        text: 'Back',
                        onClick: () => history.back()
                    }),
                    topSearch
                ]),
                el('div', { className: 'ytf-group' }, [
                    el('button', {
                        id: 'ytf-watch-mpv-btn',
                        className: 'ytf-btn ytf-btn-mpv',
                        style: 'display:none',
                        text: 'Watch Ad-Free (mpv)',
                        onClick: watchCurrentInMpv
                    }),
                    el('button', {
                        className: 'ytf-btn ytf-btn-accent',
                        text: 'Continue Watching',
                        onClick: () => toggleDrawer()
                    }),
                    el('button', {
                        className: 'ytf-btn',
                        text: 'YT History',
                        onClick: () => { location.href = 'https://www.youtube.com/feed/history'; }
                    }),
                    el('button', {
                        className: 'ytf-btn',
                        text: 'Watch Later',
                        onClick: () => { location.href = 'https://www.youtube.com/playlist?list=WL'; }
                    }),
                    el('button', {
                        id: 'ytf-mode-btn',
                        className: 'ytf-btn',
                        text: 'Default: WebView (Sync)',
                        onClick: toggleDefaultMode
                    }),
                    el('button', {
                        id: 'ytf-acct-btn',
                        className: 'ytf-btn',
                        text: 'Account',
                        onClick: () => {
                            if (isSignedIn()) {
                                const btn = document.querySelector('#avatar-btn');
                                if (btn) btn.click();
                            } else {
                                location.href = 'https://accounts.google.com/ServiceLogin?service=youtube&continue=https%3A%2F%2Fwww.youtube.com%2F';
                            }
                        }
                    })
                ])
            ]);
            document.body.appendChild(bar);
        }

        if (!document.getElementById('ytf-launchpad')) {
            const hubSearch = el('input', {
                id: 'ytf-hub-search',
                className: 'ytf-search-input',
                type: 'text',
                placeholder: 'Search videos, lectures, tutorials, music...',
                onKeydown: (e) => {
                    if (e.key === 'Enter') navigateSearch(hubSearch.value);
                }
            });

            const launchpad = el('div', { id: 'ytf-launchpad' }, [
                el('div', { className: 'ytf-hub-inner' }, [
                    el('div', { className: 'ytf-hero' }, [
                        el('h1', { text: 'YT Focus' }),
                        el('p', { text: 'Personal distraction-free video player — no algorithmic feeds, no Shorts, no comments.' }),
                        el('div', { className: 'ytf-search-wrap' }, [
                            hubSearch,
                            el('button', {
                                className: 'ytf-search-submit',
                                text: 'Search',
                                onClick: () => navigateSearch(hubSearch.value)
                            })
                        ]),
                        el('div', { className: 'ytf-quick-links' }, [
                            el('button', {
                                className: 'ytf-btn',
                                text: 'Synced YouTube History',
                                onClick: () => { location.href = 'https://www.youtube.com/feed/history'; }
                            }),
                            el('button', {
                                className: 'ytf-btn',
                                text: 'Subscriptions (Chronological)',
                                onClick: () => { location.href = 'https://www.youtube.com/feed/subscriptions'; }
                            }),
                            el('button', {
                                className: 'ytf-btn',
                                text: 'Watch Later',
                                onClick: () => { location.href = 'https://www.youtube.com/playlist?list=WL'; }
                            }),
                            el('button', {
                                className: 'ytf-btn',
                                text: 'Sign In / Google Account',
                                onClick: () => {
                                    location.href = 'https://accounts.google.com/ServiceLogin?service=youtube&continue=https%3A%2F%2Fwww.youtube.com%2F';
                                }
                            })
                        ])
                    ]),
                    el('div', { className: 'ytf-section-hdr' }, [
                        el('h2', { text: 'Continue Watching' }),
                        el('button', {
                            className: 'ytf-btn',
                            text: 'Refresh',
                            onClick: refreshContinueWatching
                        })
                    ]),
                    el('div', { id: 'ytf-hub-grid', className: 'ytf-grid' })
                ])
            ]);
            document.body.appendChild(launchpad);
        }

        if (!document.getElementById('ytf-drawer')) {
            const drawer = el('div', { id: 'ytf-drawer' }, [
                el('div', { className: 'ytf-drawer-hdr' }, [
                    el('strong', { text: 'Continue Watching' }),
                    el('button', {
                        className: 'ytf-btn',
                        text: 'Close',
                        onClick: () => toggleDrawer(false)
                    })
                ]),
                el('div', { id: 'ytf-drawer-list', className: 'ytf-drawer-list' })
            ]);
            document.body.appendChild(drawer);
        }

        if (!document.getElementById('ytf-shorts-block')) {
            const sb = el('div', { id: 'ytf-shorts-block' }, [
                el('h2', { text: 'Shorts are hidden in Focus Mode' }),
                el('div', { className: 'ytf-group' }, [
                    el('button', {
                        className: 'ytf-btn ytf-btn-brand',
                        text: 'Back to YT Focus Home',
                        onClick: () => { location.href = 'https://www.youtube.com/'; }
                    }),
                    el('button', {
                        className: 'ytf-btn',
                        text: 'Open as Normal Video',
                        onClick: () => {
                            const vid = getVideoIdFromUrl(location.href);
                            if (vid) location.href = 'https://www.youtube.com/watch?v=' + encodeURIComponent(vid);
                        }
                    })
                ])
            ]);
            document.body.appendChild(sb);
        }
    }

    function enhanceResultCards() {
        if (!mpvAvailable) return;
        const renderers = document.querySelectorAll('ytd-video-renderer, ytd-grid-video-renderer, ytd-playlist-video-renderer');
        for (const card of renderers) {
            if (card.dataset.ytfEnhanced === '1') continue;
            const link = card.querySelector('a#video-title, a#video-title-link');
            if (!link || !link.href) continue;
            const vid = getVideoIdFromUrl(link.href);
            if (!vid) continue;
            card.dataset.ytfEnhanced = '1';

            const chanEl = card.querySelector('ytd-channel-name a');
            const titleText = (link.textContent || '').trim();
            const chanText = chanEl ? chanEl.textContent.trim() : '';

            const btn = el('button', {
                className: 'ytf-result-mpv-btn',
                text: 'Ad-Free mpv',
                onClick: (e) => {
                    e.preventDefault();
                    e.stopPropagation();
                    openVideo(vid, 0, titleText, chanText, 'mpv');
                }
            });
            const metaLine = card.querySelector('#metadata-line, #title-wrapper');
            if (metaLine) {
                metaLine.appendChild(btn);
            }
        }
    }

    function syncRouteState() {
        ensureUI();
        const path = location.pathname;
        const launchpad = document.getElementById('ytf-launchpad');
        const shortsBlock = document.getElementById('ytf-shorts-block');
        const isHome = path === '/' || path === '/feed/explore';
        const isShorts = path.startsWith('/shorts/');

        if (launchpad) launchpad.classList.toggle('ytf-open', isHome);
        if (shortsBlock) shortsBlock.classList.toggle('ytf-open', isShorts);

        const topSearch = document.getElementById('ytf-top-search');
        if (topSearch && path === '/results') {
            const q = new URLSearchParams(location.search).get('search_query') || '';
            if (q && document.activeElement !== topSearch) {
                topSearch.value = q;
            }
        }

        if (isHome) {
            const v = document.querySelector('video');
            if (v && !v.paused) v.pause();
            refreshContinueWatching();
            const hubSearch = document.getElementById('ytf-hub-search');
            if (hubSearch) setTimeout(() => hubSearch.focus(), 60);
        }

        if (isShorts) {
            const v = document.querySelector('video');
            if (v && !v.paused) v.pause();
        }

        updateModeLabels();
        enhanceResultCards();
    }
    window.__ytFocusSyncRoute = syncRouteState;

    function saveCurrentVideoProgress(force) {
        if (location.pathname !== '/watch') return;
        const vid = getVideoIdFromUrl(location.href);
        if (!vid) return;
        const v = document.querySelector('video');
        if (!v || !isFinite(v.currentTime) || v.currentTime < 2) return;

        const now = Date.now();
        if (!force && vid === lastSavedVid && now - lastSavedAt < 5000) return;

        lastSavedAt = now;
        lastSavedVid = vid;

        const titleEl = document.querySelector('ytd-watch-metadata h1 yt-formatted-string, #title h1 yt-formatted-string');
        const chanEl = document.querySelector('ytd-watch-metadata ytd-channel-name a, #owner ytd-channel-name a');
        const title = titleEl ? titleEl.textContent.trim() : document.title.replace(/ - YouTube$/, '');
        const channel = chanEl ? chanEl.textContent.trim() : '';
        const dur = isFinite(v.duration) ? v.duration : 0;

        if (window.pywebview && window.pywebview.api) {
            window.pywebview.api.save_progress(vid, title, channel, v.currentTime, dur, 'webview');
        }
    }

    // Intercept clicks when Default Mode is mpv
    document.addEventListener('click', (e) => {
        if (defaultPlayer !== 'mpv' || !mpvAvailable) return;
        const anchor = e.target && e.target.closest ? e.target.closest('a[href*="/watch?v="]') : null;
        if (!anchor) return;
        if (e.metaKey || e.ctrlKey || e.shiftKey) return;
        const vid = getVideoIdFromUrl(anchor.href);
        if (!vid) return;
        e.preventDefault();
        e.stopPropagation();

        const card = anchor.closest('ytd-video-renderer, ytd-grid-video-renderer, ytd-playlist-video-renderer, ytd-rich-item-renderer');
        let title = '';
        let chan = '';
        if (card) {
            const t = card.querySelector('#video-title');
            const c = card.querySelector('ytd-channel-name a');
            if (t) title = t.textContent.trim();
            if (c) chan = c.textContent.trim();
        }
        openVideo(vid, 0, title, chan, 'mpv');
    }, true);

    // Track HTML5 video playback progress
    setInterval(() => {
        const v = document.querySelector('video');
        if (v && !v.paused && location.pathname === '/watch') {
            saveCurrentVideoProgress(false);
        }
        enhanceResultCards();
    }, 3000);

    document.addEventListener('visibilitychange', () => {
        if (document.hidden) saveCurrentVideoProgress(true);
    });
    window.addEventListener('beforeunload', () => saveCurrentVideoProgress(true));
    window.addEventListener('yt-navigate-start', () => saveCurrentVideoProgress(true));
    window.addEventListener('yt-navigate-finish', () => setTimeout(syncRouteState, 120));

    async function initBridge() {
        if (!window.pywebview || !window.pywebview.api) return;
        try {
            const cfg = await window.pywebview.api.get_config();
            mpvAvailable = Boolean(cfg && cfg.mpv_available);
            defaultPlayer = (cfg && cfg.default_player) || 'webview';
            updateModeLabels();
            refreshContinueWatching();
        } catch (e) {}
    }

    window.addEventListener('pywebviewready', initBridge);
    if (window.pywebview && window.pywebview.api) {
        initBridge();
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', syncRouteState);
    } else {
        syncRouteState();
    }
})();
"""
