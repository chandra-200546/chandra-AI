import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

APP_NAME = "CHANDRA AI"
TAGLINE = "Your Personal Windows Voice Assistant"

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
SUPABASE_URL = os.getenv("SUPABASE_URL", "")
SUPABASE_KEY = os.getenv("SUPABASE_KEY", "")

WAKE_WORDS = ["hey chandra", "okay chandra"]
CONFIRMATION_TIMEOUT_SECONDS = 15
VOICE_RATE = 185
VOICE_VOLUME = 1.0

SCREENSHOT_DIR = BASE_DIR / "screenshots"
SCREENSHOT_DIR.mkdir(exist_ok=True)

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

# Common Windows executable fallback paths
WINDOWS_APP_PATHS = {
    "chrome": [
        r"C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
        r"C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe",
    ],
    "vscode": [
        r"C:\\Users\\%USERNAME%\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe",
        r"C:\\Program Files\\Microsoft VS Code\\Code.exe",
    ],
    "spotify": [
        r"C:\\Users\\%USERNAME%\\AppData\\Roaming\\Spotify\\Spotify.exe",
        r"C:\\Program Files\\Spotify\\Spotify.exe",
    ],
}
