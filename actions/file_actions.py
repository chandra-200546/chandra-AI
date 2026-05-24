import os
import shutil
from pathlib import Path

import pyautogui


def create_folder_named(folder: str) -> str:
    target = Path.home() / folder
    target.mkdir(parents=True, exist_ok=True)
    return f"Folder ready at {target}."


def open_desktop() -> str:
    os.startfile(str(Path.home() / "Desktop"))
    return "Opening Desktop."


def open_downloads() -> str:
    os.startfile(str(Path.home() / "Downloads"))
    return "Opening Downloads."


def open_documents() -> str:
    os.startfile(str(Path.home() / "Documents"))
    return "Opening Documents."


def open_path(path_text: str) -> str:
    candidate = Path(path_text.strip().strip('"'))
    if not candidate.is_absolute():
        candidate = Path.home() / candidate
    candidate = candidate.expanduser()
    if not candidate.exists():
        return f"Path not found: {candidate}"
    os.startfile(str(candidate))
    return f"Opening {candidate}."


def explorer_new_folder() -> str:
    pyautogui.hotkey("ctrl", "shift", "n")
    return "Created new folder in File Explorer."


def explorer_rename_selected() -> str:
    pyautogui.press("f2")
    return "Rename mode opened for selected item."


def explorer_delete_selected() -> str:
    pyautogui.press("delete")
    return "Moved selected item to Recycle Bin."


def explorer_delete_selected_permanent() -> str:
    pyautogui.hotkey("shift", "delete")
    return "Permanently deleted selected item."


def explorer_copy() -> str:
    pyautogui.hotkey("ctrl", "c")
    return "Copied selected item."


def explorer_cut() -> str:
    pyautogui.hotkey("ctrl", "x")
    return "Cut selected item."


def explorer_paste() -> str:
    pyautogui.hotkey("ctrl", "v")
    return "Pasted item."


def explorer_select_all() -> str:
    pyautogui.hotkey("ctrl", "a")
    return "Selected all items."


def explorer_properties() -> str:
    pyautogui.hotkey("alt", "enter")
    return "Opened properties for selected item."


def explorer_search(query: str) -> str:
    pyautogui.hotkey("ctrl", "f")
    pyautogui.write(query, interval=0.02)
    pyautogui.press("enter")
    return f"Searching in File Explorer for {query}."


def explorer_go_back() -> str:
    pyautogui.hotkey("alt", "left")
    return "Explorer moved back."


def explorer_go_forward() -> str:
    pyautogui.hotkey("alt", "right")
    return "Explorer moved forward."


def explorer_go_up() -> str:
    pyautogui.hotkey("alt", "up")
    return "Explorer moved to parent folder."


def explorer_focus_address_bar() -> str:
    pyautogui.hotkey("alt", "d")
    return "Explorer address bar focused."


def explorer_open_quick_access() -> str:
    os.startfile("shell:Quick Access")
    return "Opened Quick Access."


def explorer_open_this_pc() -> str:
    os.startfile("shell:MyComputerFolder")
    return "Opened This PC."


def explorer_open_recycle_bin() -> str:
    os.startfile("shell:RecycleBinFolder")
    return "Opened Recycle Bin."


def explorer_open_network() -> str:
    os.startfile("shell:NetworkPlacesFolder")
    return "Opened Network."


def delete_path_safe(path_text: str) -> str:
    candidate = Path(path_text.strip().strip('"'))
    if not candidate.is_absolute():
        candidate = Path.home() / candidate
    candidate = candidate.expanduser().resolve()

    home = Path.home().resolve()
    if home not in candidate.parents and candidate != home:
        return "Delete blocked: target must be inside your user folder."
    if not candidate.exists():
        return f"Path not found: {candidate}"
    if candidate == home:
        return "Delete blocked: cannot delete your home directory."

    if candidate.is_file():
        candidate.unlink()
        return f"Deleted file: {candidate}"
    shutil.rmtree(candidate)
    return f"Deleted folder: {candidate}"
