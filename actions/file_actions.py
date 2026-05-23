import os
from pathlib import Path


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
