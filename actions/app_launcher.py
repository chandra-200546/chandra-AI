import logging
import os
import shutil
import subprocess
from pathlib import Path
from typing import Dict, List
import webbrowser

from config import WINDOWS_APP_PATHS

logger = logging.getLogger(__name__)


APP_ALIASES: Dict[str, List[str]] = {
    "chrome": ["chrome"],
    "edge": ["msedge"],
    "vscode": ["code", "vscode", "visual studio code"],
    "notepad": ["notepad"],
    "calculator": ["calc"],
    "file explorer": ["explorer"],
    "command prompt": ["cmd"],
    "settings": ["ms-settings:"],
    "spotify": ["spotify"],
}


def _start_path(path: str) -> bool:
    expanded = os.path.expandvars(path)
    p = Path(expanded)
    if p.exists():
        os.startfile(str(p))
        return True
    return False


def _try_shell_aliases(aliases: List[str]) -> bool:
    for alias in aliases:
        try:
            # Avoid false positives from shell=True when command is missing.
            resolved = shutil.which(alias)
            if not resolved:
                continue
            subprocess.Popen([resolved], shell=False)
            return True
        except Exception:
            continue
    return False


def open_app(app_key: str) -> str:
    app_key = app_key.lower().strip()

    if app_key == "settings":
        try:
            os.startfile("ms-settings:")
            return "Opening settings."
        except Exception:
            return "I could not open settings."

    fallback_paths = WINDOWS_APP_PATHS.get(app_key, [])
    for path in fallback_paths:
        if _start_path(path):
            return f"Opening {app_key}."

    aliases = APP_ALIASES.get(app_key, [app_key])
    if _try_shell_aliases(aliases):
        return f"Opening {app_key}."

    # Browser fallback: open default browser if Chrome alias/path is unavailable.
    if app_key in {"chrome", "edge"}:
        try:
            webbrowser.open("https://www.google.com")
            return f"I could not find {app_key}, so I opened your default browser."
        except Exception:
            pass

    logger.warning("Failed to launch app: %s", app_key)
    return f"I could not find {app_key} on this system."
