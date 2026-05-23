import logging

from google import genai

from config import GEMINI_API_KEY

logger = logging.getLogger(__name__)


class GeminiBrain:
    def __init__(self) -> None:
        self.client = None
        if GEMINI_API_KEY:
            try:
                self.client = genai.Client(api_key=GEMINI_API_KEY)
            except Exception as exc:
                logger.exception("Gemini init failed: %s", exc)

    def ask(self, user_prompt: str) -> str:
        if not self.client:
            return "I am not connected to Gemini. Please set GEMINI_API_KEY."

        try:
            response = self.client.models.generate_content(
                model="gemini-2.5-flash",
                contents=(
                    "You are Chandra AI, a concise helpful desktop assistant. "
                    "Reply in under 60 words unless asked for details.\n"
                    f"User: {user_prompt}"
                ),
            )
            text = getattr(response, "text", None)
            if text:
                return text.strip()
            return "I could not generate a response right now."
        except Exception as exc:
            logger.exception("Gemini request failed: %s", exc)
            return "I had trouble reaching Gemini. Please try again."
