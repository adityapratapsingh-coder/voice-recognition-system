# 🧪 QA Test Suite — VoiceRecog (Voice Recognition System)

UI / functional tests for this app using **Playwright (Python) + pytest**.

> **Note on scope:** live speech-to-text relies on the browser's Web Speech API, a real
> microphone and an online speech service, so actual transcription can't be tested
> deterministically. These tests therefore verify the interface and interactions —
> modes, language selection, and controls — which is the reliable part to automate.

## What's covered — `tests/test_ui.py`
- Page title and header render
- Default mode is "Live"
- Switching to "Accurate" mode updates the active tab
- Language selector has multiple options and can be changed
- Record button is present
- Copy / Download / Clear controls exist in the DOM

## Setup
```bash
pip install -r requirements-test.txt
playwright install chromium        # one-time: download the browser
```

## Run the tests
```bash
pytest
```
The suite serves the static app with Python's built-in HTTP server (port 8137) for the
session — nothing else to start.

To test a hosted version (e.g. GitHub Pages) instead:
```bash
# Windows
set BASE_URL=https://adityapratapsingh-coder.github.io/voice-recognition-system && pytest
# macOS / Linux
BASE_URL=https://adityapratapsingh-coder.github.io/voice-recognition-system pytest
```

## Structure
```
tests/
├── conftest.py     # serves the static app (or uses BASE_URL)
└── test_ui.py      # Playwright UI tests
pytest.ini
requirements-test.txt
```

## Sample run
```
tests/test_ui.py::test_page_title_and_header[chromium] PASSED
tests/test_ui.py::test_switch_to_accurate_mode[chromium] PASSED
...
============================== 6 passed ==============================
```
