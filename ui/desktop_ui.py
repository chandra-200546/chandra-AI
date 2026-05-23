import threading
from datetime import datetime
from pathlib import Path
from typing import Callable, List

import customtkinter as ctk

from config import APP_NAME, TAGLINE


class ChandraDesktopUI:
    def __init__(
        self,
        on_start: Callable[[], None],
        on_stop: Callable[[], None],
    ) -> None:
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.root = ctk.CTk()
        self.root.title(APP_NAME)
        self.root.geometry("980x700")
        self.root.minsize(900, 620)
        icon_path = Path(__file__).resolve().parents[1] / "assets" / "icon.ico"
        if icon_path.exists():
            self.root.iconbitmap(icon_path)

        self.on_start = on_start
        self.on_stop = on_stop

        self.status_var = ctk.StringVar(value="Idle")
        self.last_heard_var = ctk.StringVar(value="-")
        self.response_var = ctk.StringVar(value="Welcome. Press Start Listening.")
        self.history: List[str] = []

        self._build_ui()

    def _build_ui(self) -> None:
        container = ctk.CTkFrame(self.root, corner_radius=16, fg_color="#111826")
        container.pack(fill="both", expand=True, padx=18, pady=18)

        header = ctk.CTkFrame(container, fg_color="transparent")
        header.pack(fill="x", padx=18, pady=(18, 8))

        title = ctk.CTkLabel(header, text=APP_NAME, font=ctk.CTkFont("Segoe UI", 36, "bold"), text_color="#89CFF0")
        title.pack(anchor="w")

        tagline = ctk.CTkLabel(header, text=TAGLINE, font=ctk.CTkFont("Segoe UI", 15), text_color="#9BA3B4")
        tagline.pack(anchor="w", pady=(2, 0))

        orb_card = ctk.CTkFrame(container, corner_radius=24, fg_color="#182336")
        orb_card.pack(fill="x", padx=18, pady=10)

        self.status_label = ctk.CTkLabel(
            orb_card,
            textvariable=self.status_var,
            font=ctk.CTkFont("Consolas", 20, "bold"),
            text_color="#1ED760",
        )
        self.status_label.pack(pady=(16, 6))

        command_label = ctk.CTkLabel(
            orb_card,
            textvariable=self.last_heard_var,
            wraplength=860,
            justify="left",
            font=ctk.CTkFont("Segoe UI", 14),
            text_color="#DCE3F0",
        )
        command_label.pack(padx=18, pady=(0, 16), anchor="w")

        response_card = ctk.CTkFrame(container, corner_radius=14, fg_color="#101521")
        response_card.pack(fill="x", padx=18, pady=10)
        ctk.CTkLabel(response_card, text="AI Response", font=ctk.CTkFont("Segoe UI", 16, "bold")).pack(anchor="w", padx=14, pady=(12, 0))
        ctk.CTkLabel(
            response_card,
            textvariable=self.response_var,
            wraplength=860,
            justify="left",
            font=ctk.CTkFont("Segoe UI", 14),
        ).pack(anchor="w", padx=14, pady=(4, 14))

        button_row = ctk.CTkFrame(container, fg_color="transparent")
        button_row.pack(fill="x", padx=18, pady=8)

        self.start_btn = ctk.CTkButton(
            button_row,
            text="Start Listening",
            fg_color="#00A36C",
            hover_color="#008A5C",
            height=42,
            command=self._start_clicked,
        )
        self.start_btn.pack(side="left", padx=(0, 10))

        self.stop_btn = ctk.CTkButton(
            button_row,
            text="Stop Listening",
            fg_color="#C0392B",
            hover_color="#A93226",
            height=42,
            command=self._stop_clicked,
        )
        self.stop_btn.pack(side="left")

        history_card = ctk.CTkFrame(container, corner_radius=14, fg_color="#101521")
        history_card.pack(fill="both", expand=True, padx=18, pady=(8, 18))

        ctk.CTkLabel(history_card, text="Command History", font=ctk.CTkFont("Segoe UI", 16, "bold")).pack(anchor="w", padx=14, pady=(12, 4))
        self.history_box = ctk.CTkTextbox(history_card, height=280, font=ctk.CTkFont("Consolas", 12))
        self.history_box.pack(fill="both", expand=True, padx=14, pady=(0, 14))
        self.history_box.insert("0.0", "No commands yet.\n")
        self.history_box.configure(state="disabled")

    def _start_clicked(self) -> None:
        threading.Thread(target=self.on_start, daemon=True).start()

    def _stop_clicked(self) -> None:
        self.on_stop()

    def update_status(self, status: str, color: str = "#1ED760") -> None:
        self.root.after(0, lambda: self._apply_status(status, color))

    def _apply_status(self, status: str, color: str) -> None:
        self.status_var.set(status)
        self.status_label.configure(text_color=color)

    def update_last_heard(self, text: str) -> None:
        self.root.after(0, lambda: self.last_heard_var.set(text))

    def update_response(self, text: str) -> None:
        self.root.after(0, lambda: self.response_var.set(text))

    def add_history(self, command: str, response: str) -> None:
        timestamp = datetime.now().strftime("%H:%M:%S")
        entry = f"[{timestamp}] YOU: {command}\n[{timestamp}] CHANDRA: {response}\n\n"
        self.root.after(0, lambda: self._append_history(entry))

    def _append_history(self, entry: str) -> None:
        self.history_box.configure(state="normal")
        if "No commands yet." in self.history_box.get("0.0", "end"):
            self.history_box.delete("0.0", "end")
        self.history_box.insert("end", entry)
        self.history_box.see("end")
        self.history_box.configure(state="disabled")

    def run(self) -> None:
        self.root.mainloop()
