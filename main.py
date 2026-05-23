import logging
import threading

from ai.gemini_brain import GeminiBrain
from config import APP_NAME, LOG_LEVEL
from core.command_parser import extract_wake_command
from core.command_router import CommandRouter
from core.safety import SafetyGuard
from database.supabase_client import SupabaseService
from speech.listener import VoiceListener
from speech.speaker import VoiceSpeaker
from ui.desktop_ui import ChandraDesktopUI


logging.basicConfig(
    level=getattr(logging, LOG_LEVEL.upper(), logging.INFO),
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(APP_NAME)


class ChandraAIApp:
    def __init__(self) -> None:
        self.db = SupabaseService()
        self.speaker = VoiceSpeaker()
        self.ai_brain = GeminiBrain()
        self.safety = SafetyGuard()
        self.router = CommandRouter(self.db, self.ai_brain, self.safety)

        self.ui = ChandraDesktopUI(on_start=self.start_listening, on_stop=self.stop_listening)
        self.listener = VoiceListener(on_text=self._on_heard_text)
        self._listen_thread: threading.Thread | None = None
        self.listening = False

    def start_listening(self) -> None:
        if self.listening:
            return

        self.listening = True
        self.ui.update_status("Listening...", "#00E5FF")
        self.speaker.speak("Chandra AI is listening.")

        self._listen_thread = threading.Thread(target=self.listener.start_continuous, daemon=True)
        self._listen_thread.start()

    def stop_listening(self) -> None:
        if not self.listening:
            return
        self.listening = False
        self.listener.stop()
        self.ui.update_status("Stopped", "#F39C12")
        self.speaker.speak("Listening stopped.")

    def _on_heard_text(self, heard_text: str) -> None:
        self.ui.update_last_heard(heard_text)

        if heard_text.startswith("[WARN]") or heard_text.startswith("[ERROR]"):
            clean = heard_text.replace("[WARN]", "").replace("[ERROR]", "").strip()
            self.ui.update_response(clean)
            self.speaker.speak(clean)
            self.db.insert_system_log("listener", heard_text)
            return

        command = extract_wake_command(heard_text)
        if not command:
            return

        response, action_type = self.router.route(command)

        self.ui.update_response(response)
        self.ui.add_history(command, response)
        self.speaker.speak(response)

        self.db.insert_command_history(command, response, action_type)

    def run(self) -> None:
        self.ui.run()


if __name__ == "__main__":
    app = ChandraAIApp()
    app.run()
