# 🎙️ VoiceRecog Cloud — Real-Time Voice Recognition System

A browser-based, real-time **speech-to-text** web application. Speak into your microphone and
watch your words appear live on screen. Built as a single, self-contained HTML/CSS/JavaScript
app using the browser's built-in **Web Speech API** — **no API keys, no backend, no installation**.

## Features
- ⚡ **Live Mode** — words appear in real time as you speak (best for demos)
- 🎯 **Accurate Mode** — processes 5-second segments for higher accuracy
- 🌐 **Multi-language** recognition (selectable from a dropdown)
- 📋 **Copy**, 💾 **Download** and 🗑️ **Clear** the transcribed text
- 🎨 Clean, modern dark UI

## Tech
- HTML, CSS, JavaScript (single file, zero dependencies)
- Web Speech API (`SpeechRecognition`) for speech-to-text
- `getUserMedia` for microphone access

> No API keys or cloud credentials are used — speech recognition runs through the browser's
> native Web Speech API.

## How to run
Just open **`index.html`** in a browser (Google Chrome / Microsoft Edge recommended — they have
the best Web Speech API support). Allow microphone access when prompted, pick a mode, and start speaking.

## Live demo (optional)
This is a static site, so it can be hosted free on **GitHub Pages**:
1. Push this repo to GitHub.
2. Repo → **Settings → Pages** → Source: **Deploy from a branch** → Branch: **main** / **/(root)** → Save.
3. After a minute your live link appears, e.g. `https://<username>.github.io/voice-recognition-system/`.

## Note
Speech recognition requires a Chromium-based browser and an internet connection (the Web Speech
API streams audio to the browser's recognition service). It does not work fully offline.

---
*B.Tech CSE 2025–26 · BBD University, Lucknow*
