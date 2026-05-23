from typing import Tuple

from actions.app_launcher import open_app
from actions.automation_actions import type_text
from actions.browser_actions import open_site, search_google, search_youtube
from actions.file_actions import create_folder_named, open_desktop, open_documents, open_downloads
from actions.system_actions import (
    decrease_volume,
    increase_volume,
    lock_laptop,
    mute_volume,
    restart_laptop,
    shutdown_laptop,
    take_screenshot,
)
from ai.gemini_brain import GeminiBrain
from core.safety import SafetyGuard
from database.supabase_client import SupabaseService


class CommandRouter:
    def __init__(self, db: SupabaseService, ai_brain: GeminiBrain, safety: SafetyGuard) -> None:
        self.db = db
        self.ai_brain = ai_brain
        self.safety = safety

    def route(self, command: str) -> Tuple[str, str]:
        cmd = command.lower().strip()

        maybe_confirmed = self.safety.validate_confirmation(cmd)
        if maybe_confirmed == "shutdown":
            response = shutdown_laptop()
            return response, "system"
        if maybe_confirmed == "restart":
            response = restart_laptop()
            return response, "system"
        if maybe_confirmed == "Confirmation timed out.":
            return "Confirmation timed out. Please repeat the command.", "safety"

        if cmd in ["open chrome", "open edge", "open vscode", "open visual studio code", "open notepad", "open calculator", "open spotify"]:
            key = cmd.replace("open ", "").replace("visual studio code", "vscode")
            return open_app(key), "app"
        if cmd == "open file explorer":
            return open_app("file explorer"), "app"
        if cmd == "open command prompt":
            return open_app("command prompt"), "app"
        if cmd == "open settings":
            return open_app("settings"), "app"

        if cmd in ["open youtube", "open google", "open github", "open linkedin", "open myupscmentor", "open myupscmentor.life"]:
            site = cmd.replace("open ", "")
            return open_site(site), "web"

        if cmd.startswith("open ") and "." in cmd:
            site = cmd.replace("open ", "", 1)
            return open_site(site), "web"

        if cmd.startswith("search google for "):
            query = command[len("search google for "):].strip()
            return search_google(query), "web"
        if cmd.startswith("search youtube for "):
            query = command[len("search youtube for "):].strip()
            return search_youtube(query), "web"

        if cmd == "take screenshot":
            return take_screenshot(), "system"
        if cmd == "increase volume":
            return increase_volume(), "system"
        if cmd == "decrease volume":
            return decrease_volume(), "system"
        if cmd == "mute volume":
            return mute_volume(), "system"
        if cmd == "lock laptop":
            return lock_laptop(), "system"
        if cmd == "shutdown laptop":
            return self.safety.request_confirmation("shutdown"), "safety"
        if cmd == "restart laptop":
            return self.safety.request_confirmation("restart"), "safety"

        if cmd.startswith("create folder named "):
            folder = command[len("create folder named "):].strip()
            return create_folder_named(folder), "file"
        if cmd == "open desktop":
            return open_desktop(), "file"
        if cmd == "open downloads":
            return open_downloads(), "file"
        if cmd == "open documents":
            return open_documents(), "file"

        if cmd.startswith("type "):
            text = command[len("type "):]
            return type_text(text), "automation"

        ai_text = self.ai_brain.ask(command)
        self.db.insert_ai_conversation(command, ai_text)
        return ai_text, "ai"
