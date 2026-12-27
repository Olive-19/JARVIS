# JARVIS: AI-ASSISTANT

### Developer: Mohammed Fahad Shamsi
### GitHub: Olive-19
### Year: 2025

---

JARVIS (Just A Rather Very Intelligent System) is a Python-based voice assistant inspired by Iron Man. The assistant is designed to perform various everyday tasks using voice commands and artificial intelligence.

It can recognize speech, respond with voice output, provide weather updates, fetch news headlines, play music, and answer general queries using Gemini AI integration.

This project combines concepts of automation, APIs, speech recognition, file handling, and AI to create an interactive desktop assistant experience.

---

## Features

* Voice Recognition
* AI-Powered Responses
* Weather Updates
* News Headlines
* Music Playback
* Opening selected webpages

---

## Project Structure

- `main.py`: The main source code file that integrates voice-recognition features, wake-word detection (`"Jarvis"`), text-to-speech output (`pyttsx3` and `gTTS`/`pygame`), webpage automation, music playback via `musicLibrary`, news headline fetching via the Event Registry API, and fallback AI query handling powered by Google Gemini (`gemini-2.5-flash`).

- `musicLibrary.py`: A helper module containing a `music` dictionary that maps song names (spoken keywords) to their corresponding playback URLs.

- `client.py`: A secure file containing your API key.

---

## Supported Voice Commands

Once JARVIS is running, say **"Jarvis"** to activate the assistant. After it responds, use any of the following commands:

### Opening Websites
- **"Open Code With Harry"** – Opens `codewithharry.com`
- **"Open Striver"** – Opens `takeuforward.org`
- **"Open DSA"** – Opens `leetcode.com`
- **"Open Hacker"** – Opens `hackerrank.com`
- **"Open GitHub"** – Opens `github.com`
- **"Open LinkedIn"** – Opens `linkedin.com`
- **"Open SLCM Portal"** – Opens `mujslcm.jaipur.manipal.edu`
- **"Open LMS Portal"** – Opens `mujlms.manipal.edu`
- **"Open Coursera"** – Opens `coursera.org`
- **"Open Google"** – Opens `google.com`
- **"Open YouTube"** – Opens `youtube.com`
- **"Open Instagram"** – Opens `instagram.com`
- **"Open Facebook"** – Opens `facebook.com`
- **"Open Typing Speed Test"** – Opens `monkeytype.com`
- **"Open Typing"** – Opens `typing.com`

### Media, News & AI
- **"Play `<song>`"** – Looks up `<song>` in `musicLibrary.music` and opens the link in your browser.
- **"Headlines"** – Fetches and reads out the latest 3 English/Urdu headlines related to AI, Science, Engineering, Tech, Education, and Jobs via the Event Registry API.
- **General Queries** – Any other spoken command is sent to Google Gemini (`gemini-2.5-flash`) with a JARVIS system instruction for concise, direct responses.

---

## Getting Started

### Prerequisites
- Python 3.x installed on your system
- A working microphone and internet connection (for Google Speech Recognition, Gemini API, and News API)
- A Google Gemini API key
- An Event Registry (News) API key

### Installation
Install the required dependencies using `pip`:

```bash
pip install SpeechRecognition pyttsx3 requests pygame openai google-genai gTTS pyaudio
```

---

Feel free to fork the repository, add your own ridiculous features, or drop a star if you enjoyed the humour. 
If you find a bug..... Well, it's not a bug Comrade. Its a established feature.

---