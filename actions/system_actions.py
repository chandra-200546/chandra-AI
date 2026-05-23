import ctypes
import subprocess
from datetime import datetime
from pathlib import Path

import keyboard
import pyautogui

from config import SCREENSHOT_DIR


def take_screenshot() -> str:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_file = SCREENSHOT_DIR / f"screenshot_{timestamp}.png"
    image = pyautogui.screenshot()
    image.save(out_file)
    return f"Screenshot captured: {out_file.name}."


def increase_volume() -> str:
    for _ in range(5):
        keyboard.send("volume up")
    return "Increased volume."


def decrease_volume() -> str:
    for _ in range(5):
        keyboard.send("volume down")
    return "Decreased volume."


def mute_volume() -> str:
    keyboard.send("volume mute")
    return "Volume muted."


def lock_laptop() -> str:
    ctypes.windll.user32.LockWorkStation()
    return "Locking laptop."


def shutdown_laptop() -> str:
    subprocess.Popen("shutdown /s /t 0", shell=True)
    return "Shutting down laptop."


def restart_laptop() -> str:
    subprocess.Popen("shutdown /r /t 0", shell=True)
    return "Restarting laptop."
