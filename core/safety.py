from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Optional

from config import CONFIRMATION_TIMEOUT_SECONDS


@dataclass
class PendingConfirmation:
    action: str
    created_at: datetime


class SafetyGuard:
    def __init__(self) -> None:
        self.pending: Optional[PendingConfirmation] = None

    def request_confirmation(self, action: str) -> str:
        self.pending = PendingConfirmation(action=action, created_at=datetime.now())
        return f"Are you sure? Say confirm {action}."

    def validate_confirmation(self, command: str) -> Optional[str]:
        if not self.pending:
            return None

        if datetime.now() - self.pending.created_at > timedelta(seconds=CONFIRMATION_TIMEOUT_SECONDS):
            self.pending = None
            return "Confirmation timed out."

        expected = f"confirm {self.pending.action}"
        if command.strip().lower() == expected:
            action = self.pending.action
            self.pending = None
            return action

        return None

    def clear(self) -> None:
        self.pending = None
