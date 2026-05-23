import logging
import threading

import pyttsx3

from config import VOICE_RATE, VOICE_VOLUME

logger = logging.getLogger(__name__)


class VoiceSpeaker:
    def __init__(self) -> None:
        self.engine = pyttsx3.init()
        self.engine.setProperty("rate", VOICE_RATE)
        self.engine.setProperty("volume", VOICE_VOLUME)
        self._lock = threading.Lock()

    def speak(self, text: str) -> None:
        if not text:
            return
        def _run() -> None:
            with self._lock:
                try:
                    self.engine.say(text)
                    self.engine.runAndWait()
                except Exception as exc:
                    logger.exception("TTS failure: %s", exc)

        threading.Thread(target=_run, daemon=True).start()
