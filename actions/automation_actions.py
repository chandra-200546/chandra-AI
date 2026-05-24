import pyautogui


def type_text(text: str) -> str:
    pyautogui.write(text, interval=0.02)
    return "Typed your text."


def press_enter() -> str:
    pyautogui.press("enter")
    return "Pressed Enter."


def browser_new_tab() -> str:
    pyautogui.hotkey("ctrl", "t")
    return "Opened a new browser tab."


def browser_close_tab() -> str:
    pyautogui.hotkey("ctrl", "w")
    return "Closed current browser tab."


def browser_next_tab() -> str:
    pyautogui.hotkey("ctrl", "tab")
    return "Switched to next tab."


def browser_previous_tab() -> str:
    pyautogui.hotkey("ctrl", "shift", "tab")
    return "Switched to previous tab."


def browser_refresh() -> str:
    pyautogui.press("f5")
    return "Refreshed current page."


def browser_go_back() -> str:
    pyautogui.hotkey("alt", "left")
    return "Went back to previous page."


def browser_go_forward() -> str:
    pyautogui.hotkey("alt", "right")
    return "Went forward to next page."


def page_scroll_down() -> str:
    pyautogui.scroll(-700)
    return "Scrolled down."


def page_scroll_up() -> str:
    pyautogui.scroll(700)
    return "Scrolled up."


def page_zoom_in() -> str:
    pyautogui.hotkey("ctrl", "+")
    return "Zoomed in."


def page_zoom_out() -> str:
    pyautogui.hotkey("ctrl", "-")
    return "Zoomed out."


def page_zoom_reset() -> str:
    pyautogui.hotkey("ctrl", "0")
    return "Reset page zoom."


def global_play_pause() -> str:
    pyautogui.press("playpause")
    return "Toggled media play or pause."


def global_next_track() -> str:
    pyautogui.press("nexttrack")
    return "Skipped to next track."


def global_previous_track() -> str:
    pyautogui.press("prevtrack")
    return "Moved to previous track."


def window_minimize() -> str:
    pyautogui.hotkey("win", "down")
    return "Minimized current window."


def window_maximize() -> str:
    pyautogui.hotkey("win", "up")
    return "Maximized current window."


def window_close() -> str:
    pyautogui.hotkey("alt", "f4")
    return "Closed current window."


def window_switch() -> str:
    pyautogui.hotkey("alt", "tab")
    return "Switched to another window."
