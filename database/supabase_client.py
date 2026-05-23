import logging
from typing import Optional

from supabase import Client, create_client

from config import SUPABASE_KEY, SUPABASE_URL

logger = logging.getLogger(__name__)


class SupabaseService:
    def __init__(self) -> None:
        self.client: Optional[Client] = None
        self._write_disabled = False
        if SUPABASE_URL and SUPABASE_KEY:
            try:
                self.client = create_client(SUPABASE_URL, SUPABASE_KEY)
                logger.info("Supabase client initialized.")
            except Exception as exc:
                logger.exception("Supabase client initialization failed: %s", exc)
        else:
            logger.warning("Supabase credentials missing. DB logging disabled.")

    def available(self) -> bool:
        return self.client is not None and not self._write_disabled

    def _disable_writes_on_auth_error(self, exc: Exception) -> None:
        text = str(exc).lower()
        if "row-level security" in text or "401" in text or "42501" in text:
            self._write_disabled = True
            logger.error(
                "Supabase write disabled due to auth/RLS policy error. "
                "Apply insert policies for anon access, then restart app."
            )

    def insert_command_history(self, command: str, response: str, action_type: str) -> None:
        if not self.client or self._write_disabled:
            return
        payload = {
            "command": command,
            "response": response,
            "action_type": action_type,
        }
        try:
            self.client.table("command_history").insert(payload).execute()
        except Exception as exc:
            logger.exception("Failed writing command history: %s", exc)
            self._disable_writes_on_auth_error(exc)

    def insert_ai_conversation(self, user_message: str, ai_response: str) -> None:
        if not self.client or self._write_disabled:
            return
        payload = {
            "user_message": user_message,
            "ai_response": ai_response,
        }
        try:
            self.client.table("ai_conversations").insert(payload).execute()
        except Exception as exc:
            logger.exception("Failed writing AI conversation: %s", exc)
            self._disable_writes_on_auth_error(exc)

    def insert_system_log(self, log_type: str, message: str) -> None:
        if not self.client or self._write_disabled:
            return
        payload = {
            "log_type": log_type,
            "message": message,
        }
        try:
            self.client.table("system_logs").insert(payload).execute()
        except Exception as exc:
            logger.exception("Failed writing system log: %s", exc)
            self._disable_writes_on_auth_error(exc)
