import logging
import threading
from typing import Callable, Optional

import speech_recognition as sr

logger = logging.getLogger(__name__)


class VoiceListener:
    def __init__(self, on_text: Callable[[str], None]) -> None:
        self.on_text = on_text
        self.recognizer = sr.Recognizer()
        self.microphone: Optional[sr.Microphone] = None
        self._stop_event = threading.Event()

    def start_continuous(self) -> None:
        self._stop_event.clear()
        try:
            self.microphone = sr.Microphone()
        except OSError as exc:
            logger.exception("Microphone not available: %s", exc)
            self.on_text("[ERROR] Microphone not available.")
            return

        # Keep a single microphone context open for the whole loop.
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1.0)
            while not self._stop_event.is_set():
                try:
                    audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=7)
                    text = self.recognizer.recognize_google(audio)
                    self.on_text(text)
                except sr.WaitTimeoutError:
                    continue
                except sr.UnknownValueError:
                    self.on_text("[WARN] I could not understand the command.")
                except sr.RequestError as exc:
                    logger.exception("Speech API request error: %s", exc)
                    self.on_text("[ERROR] Speech recognition service error.")
                except Exception as exc:
                    logger.exception("Unexpected listener error: %s", exc)
                    self.on_text(f"[ERROR] Listener failed: {exc}")
                    break

    def stop(self) -> None:
        self._stop_event.set()
