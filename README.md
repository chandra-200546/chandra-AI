# CHANDRA AI

**Your Personal Windows Voice Assistant**

CHANDRA AI is a modular Python desktop assistant for Windows 10/11 that listens for wake words (`hey chandra`, `okay chandra`), executes productivity/system commands, and falls back to Gemini AI for general questions.

## Features

- Wake-word based activation
- Continuous microphone listening with ambient noise calibration
- Offline text-to-speech responses (`pyttsx3`)
- Futuristic CustomTkinter dark desktop interface
- Predefined command routing (apps, web, files, automation, system)
- Safety confirmations for dangerous commands (shutdown/restart)
- Gemini fallback using latest `google-genai` SDK
- Supabase-ready logging architecture
- Command history and AI conversation persistence

## Screenshots

Add screenshots here after launch:

- `assets/ui-main.png`
- `assets/ui-history.png`

## Project Structure

```text
chandra-ai/
+-- main.py
+-- requirements.txt
+-- README.md
+-- .env.example
+-- config.py
+-- sql/
¦   +-- supabase_schema.sql
+-- database/
¦   +-- supabase_client.py
+-- speech/
¦   +-- listener.py
¦   +-- speaker.py
+-- ai/
¦   +-- gemini_brain.py
+-- actions/
¦   +-- app_launcher.py
¦   +-- browser_actions.py
¦   +-- system_actions.py
¦   +-- file_actions.py
¦   +-- automation_actions.py
+-- core/
¦   +-- command_router.py
¦   +-- command_parser.py
¦   +-- safety.py
+-- ui/
¦   +-- desktop_ui.py
+-- assets/
    +-- icon.ico
```

## Installation

1. Install Python 3.10+.
2. Open terminal in `chandra-ai`.
3. Create virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\activate
   ```
4. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
5. Copy env file:
   ```powershell
   copy .env.example .env
   ```
6. Fill `.env` with Gemini and Supabase credentials.

## Supabase Setup

1. Create a Supabase project.
2. Open SQL Editor and run:
   - `sql/supabase_schema.sql`
3. Get project URL and `anon` or service role key.
4. Add to `.env`:
   - `SUPABASE_URL`
   - `SUPABASE_KEY`

## Gemini Setup

1. Create Gemini API key.
2. Add to `.env`:
   - `GEMINI_API_KEY`

## Environment Variables

```env
GEMINI_API_KEY=
SUPABASE_URL=
SUPABASE_KEY=
LOG_LEVEL=INFO
```

## Run

```powershell
python main.py
```

## Example Voice Commands

- "Hey Chandra open VS Code"
- "Hey Chandra open Chrome"
- "Hey Chandra search YouTube for Python tutorial"
- "Hey Chandra take screenshot"
- "Hey Chandra type hello world"
- "Hey Chandra open myupscmentor.life"
- "Hey Chandra explain recursion"

## Troubleshooting

- `pyaudio` install error:
  - Install Visual C++ build tools or use a matching wheel for your Python version.
- Microphone not detected:
  - Verify Windows microphone permissions.
- Gemini not responding:
  - Confirm `GEMINI_API_KEY` is valid and network is available.
- Supabase logs missing:
  - Confirm table schema exists and key has insert permissions.
- App launch issues:
  - Some apps require custom install path adjustments in `config.py`.

## Future Roadmap

- Voice typing mode toggle
- AI memory/context windows
- Multi-language recognition and speaking
- Floating assistant widget
- Minimize to tray
- Startup on boot option
- Custom wake-word settings panel
- Command analytics dashboard
- Offline FAQ response bank

## Notes

- Designed for Windows 10/11.
- Shutdown/restart commands require explicit spoken confirmation.
- If Supabase or Gemini credentials are missing, assistant still runs with graceful fallback.
