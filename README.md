# J.A.R.V.I.S. — AI Desktop Voice Assistant

A Python-based, voice-activated AI personal assistant inspired by J.A.R.V.I.S., featuring a real-time animated multi-mode Web HUD (`pywebview`), Google Gemini AI integration, and Windows system automation.

---

## Features

- **Conversational AI (Gemini):** Powered by `gemini-3.5-flash-lite` for short, crisp, voice-friendly responses.
- **3-in-1 Animated Web HUD:** Interactive HTML/CSS/JS interface embedded via `pywebview` with live state animations (`idle`, `listening`, `thinking`, `speaking`):
  - **Arc Reactor Mode:** Multi-layered rotating Iron Man-style HUD.
  - **Minimal Orb Mode:** Clean, distraction-free glowing orb.
  - **AI Dashboard Mode:** Split layout with a live conversation log.
- **Voice-Activated Mode Switching:** Switch themes hands-free (*"Dashboard mode"*, *"Orb mode"*, *"Reactor mode"*).
- **System & App Automation:** Open/close Windows apps (Notepad, Calculator, Paint, VS Code, Spotify), control media/volume, and run Google/YouTube searches.
- **Real-Time APIs:** Fetches live weather (OpenWeatherMap) and top news headlines (NewsAPI).
- **Indian English Speech Tuning:** Configured with `en-IN` speech recognition and tuned pause thresholds for accurate multi-word name detection.

---

## Tech Stack

- **Language:** Python 3.12
- **AI Model:** Google Gemini API (`google-genai`)
- **GUI:** `pywebview`, HTML5, CSS3, JavaScript
- **Voice & Audio:** `SpeechRecognition`, `PyAudio`, Windows PowerShell TTS (`System.Speech`)
- **Automation & APIs:** `subprocess`, `pyautogui`, `requests`, `python-dotenv`

---

## Project Structure

```text
JARVIS/
├── main.py              # Core voice loop, Gemini AI, automation & HUD bridge
├── hud.html             # Multi-mode animated HUD (Arc Reactor, Orb, Dashboard)
├── requirements.txt     # Python dependencies
├── .gitignore           # Excludes .env and venv from version control
└── .env                 # API keys (not pushed to GitHub)