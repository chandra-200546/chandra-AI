from config import WAKE_WORDS


def extract_wake_command(text: str) -> str:
    lowered = (text or "").strip().lower()
    for wake in WAKE_WORDS:
        if wake in lowered:
            return lowered.split(wake, 1)[1].strip()
    return ""
