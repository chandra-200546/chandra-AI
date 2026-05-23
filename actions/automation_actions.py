import pyautogui


def type_text(text: str) -> str:
    pyautogui.write(text, interval=0.02)
    return "Typed your text."
