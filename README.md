# CHANDRA AI

**Your Personal Windows Voice Assistant**

CHANDRA AI is a modular Python desktop assistant for Windows 10/11 that listens for wake words (`hey chandra`, `okay chandra`), executes productivity/system commands, controls YouTube playback, and falls back to Gemini AI for general questions.

## Features

- Wake-word based activation
- Continuous microphone listening with ambient noise calibration
- Offline text-to-speech responses (`pyttsx3`)
- Futuristic CustomTkinter dark desktop interface
- Predefined command routing (apps, web, files, automation, system)
- YouTube in-tab controls (play, pause, next, skip, captions, fullscreen)
- Browser in-tab controls (new tab, close tab, refresh, back/forward, scroll, zoom)
- Global media controls (play/pause, next track, previous track)
- Window controls (minimize, maximize, switch, close)
- Advanced File Explorer controls (copy, cut, paste, rename, sidebar, search, delete)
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
|-- main.py
|-- requirements.txt
|-- README.md
|-- .env.example
|-- config.py
|-- sql/
|   |-- supabase_schema.sql
|-- database/
|   |-- supabase_client.py
|-- speech/
|   |-- listener.py
|   |-- speaker.py
|-- ai/
|   |-- gemini_brain.py
|-- actions/
|   |-- app_launcher.py
|   |-- browser_actions.py
|   |-- system_actions.py
|   |-- file_actions.py
|   |-- automation_actions.py
|-- core/
|   |-- command_parser.py
|   |-- command_router.py
|   |-- safety.py
|-- ui/
|   |-- desktop_ui.py
|-- assets/
    |-- icon.ico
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
3. Get project URL and anon key.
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
- "Hey Chandra play song Believer"
- "Hey Chandra play Naatu Naatu on YouTube"
- "Hey Chandra youtube pause"
- "Hey Chandra youtube resume"
- "Hey Chandra youtube next video"
- "Hey Chandra youtube rewind"
- "Hey Chandra youtube fullscreen"
- "Hey Chandra youtube captions"
- "Hey Chandra new tab"
- "Hey Chandra close tab"
- "Hey Chandra refresh page"
- "Hey Chandra go back"
- "Hey Chandra open browser"
- "Hey Chandra go to github.com"
- "Hey Chandra search browser for ai news"
- "Hey Chandra find on page pricing"
- "Hey Chandra open browser history"
- "Hey Chandra open browser downloads"
- "Hey Chandra open incognito"
- "Hey Chandra open devtools"
- "Hey Chandra view page source"
- "Hey Chandra print page"
- "Hey Chandra scroll down"
- "Hey Chandra zoom in"
- "Hey Chandra play music"
- "Hey Chandra next song"
- "Hey Chandra minimize window"
- "Hey Chandra switch window"
- "Hey Chandra open this pc"
- "Hey Chandra open quick access"
- "Hey Chandra open recycle bin"
- "Hey Chandra explorer new folder"
- "Hey Chandra explorer rename"
- "Hey Chandra explorer copy"
- "Hey Chandra explorer paste"
- "Hey Chandra explorer properties"
- "Hey Chandra explorer search budget"
- "Hey Chandra delete path Documents/old_notes"
- "Hey Chandra confirm delete path"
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
- YouTube control commands work best when a YouTube tab is active and focused.
