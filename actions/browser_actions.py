import webbrowser
from time import sleep
from urllib.parse import quote_plus

import pyautogui


def open_browser() -> str:
    webbrowser.open("https://www.google.com", new=2)
    return "Opening browser."


def open_site(site: str) -> str:
    mappings = {
        "youtube": "https://www.youtube.com",
        "google": "https://www.google.com",
        "github": "https://github.com",
        "linkedin": "https://www.linkedin.com",
        "myupscmentor": "https://myupscmentor.life",
        "myupscmentor.life": "https://myupscmentor.life",
    }
    target = mappings.get(site.lower().strip())
    if not target:
        if site.startswith("http://") or site.startswith("https://"):
            target = site
        else:
            target = f"https://{site}"
    webbrowser.open(target)
    return f"Opening {site}."


def search_google(query: str) -> str:
    webbrowser.open(f"https://www.google.com/search?q={quote_plus(query)}")
    return f"Searching Google for {query}."


def search_youtube(query: str) -> str:
    webbrowser.open(f"https://www.youtube.com/results?search_query={quote_plus(query)}")
    return f"Searching YouTube for {query}."


def play_on_youtube(query: str) -> str:
    # Open results page and try to trigger the first result for hands-free flow.
    webbrowser.open(f"https://www.youtube.com/results?search_query={quote_plus(query)}")
    sleep(3)
    pyautogui.press("/")
    sleep(0.3)
    pyautogui.press("escape")
    sleep(0.2)
    pyautogui.press("tab")
    sleep(0.2)
    pyautogui.press("tab")
    sleep(0.2)
    pyautogui.press("enter")
    return f"Playing {query} on YouTube."


def youtube_play_pause() -> str:
    pyautogui.press("k")
    return "Toggled play or pause on YouTube."


def youtube_pause() -> str:
    pyautogui.press("k")
    return "Paused YouTube."


def youtube_resume() -> str:
    pyautogui.press("k")
    return "Resumed YouTube."


def youtube_next_video() -> str:
    pyautogui.hotkey("shift", "n")
    return "Playing next YouTube video."


def youtube_previous_video() -> str:
    pyautogui.hotkey("shift", "p")
    return "Playing previous YouTube video."


def youtube_forward_10s() -> str:
    pyautogui.press("l")
    return "Skipped forward 10 seconds."


def youtube_rewind_10s() -> str:
    pyautogui.press("j")
    return "Rewound 10 seconds."


def youtube_toggle_mute() -> str:
    pyautogui.press("m")
    return "Toggled YouTube mute."


def youtube_volume_up() -> str:
    pyautogui.press("up")
    return "Increased YouTube volume."


def youtube_volume_down() -> str:
    pyautogui.press("down")
    return "Decreased YouTube volume."


def youtube_toggle_fullscreen() -> str:
    pyautogui.press("f")
    return "Toggled YouTube fullscreen."


def youtube_toggle_captions() -> str:
    pyautogui.press("c")
    return "Toggled YouTube captions."


def youtube_like_video() -> str:
    return "Like action is not mapped to a stable YouTube shortcut yet."


def browser_focus_address_bar() -> str:
    pyautogui.hotkey("ctrl", "l")
    return "Focused browser address bar."


def browser_open_url(url_or_domain: str) -> str:
    target = url_or_domain.strip()
    if not target.startswith("http://") and not target.startswith("https://"):
        target = f"https://{target}"
    pyautogui.hotkey("ctrl", "l")
    pyautogui.write(target, interval=0.01)
    pyautogui.press("enter")
    return f"Opening {target}."


def browser_search(query: str) -> str:
    pyautogui.hotkey("ctrl", "l")
    pyautogui.write(query, interval=0.01)
    pyautogui.press("enter")
    return f"Searching browser for {query}."


def browser_open_history() -> str:
    pyautogui.hotkey("ctrl", "h")
    return "Opened browser history."


def browser_open_downloads() -> str:
    pyautogui.hotkey("ctrl", "j")
    return "Opened browser downloads."


def browser_open_bookmarks() -> str:
    pyautogui.hotkey("ctrl", "shift", "b")
    return "Toggled bookmarks bar."


def browser_open_bookmark_manager() -> str:
    pyautogui.hotkey("ctrl", "shift", "o")
    return "Opened bookmark manager."


def browser_open_incognito() -> str:
    pyautogui.hotkey("ctrl", "shift", "n")
    return "Opened incognito window."


def browser_open_devtools() -> str:
    pyautogui.hotkey("ctrl", "shift", "i")
    return "Opened developer tools."


def browser_view_source() -> str:
    pyautogui.hotkey("ctrl", "u")
    return "Opened page source."


def browser_find_text(text: str) -> str:
    pyautogui.hotkey("ctrl", "f")
    pyautogui.write(text, interval=0.01)
    return f"Finding {text} on page."


def browser_save_page() -> str:
    pyautogui.hotkey("ctrl", "s")
    return "Opened save page dialog."


def browser_print_page() -> str:
    pyautogui.hotkey("ctrl", "p")
    return "Opened print dialog."
