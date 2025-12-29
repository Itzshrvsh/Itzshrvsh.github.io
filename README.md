# NextGen App Store Setup

This is an automated Android app store catalog that uses a local LLM (Ollama) to generate professional content for new APK files.

## Prerequisites

1.  **Ollama**: Install [Ollama](https://ollama.com/) and run `ollama pull llama3`.
2.  **Python 3.x**: Ensure Python is installed.
3.  **Dependencies**: Run `pip install watchdog requests`.

## Directory Structure

- `apks/`: Drop your new APK files here.
- `images/`: Drop your app screenshots/icons here. They should have the same base name as the APK (e.g., `MyApp.apk` -> `MyApp.webp` or `MyApp.png`).
- `site/`: This folder contains the generated website.
- `scripts/`: Contains the backend logic (`watcher.py`, `generator.py`).
- `templates/`: HTML templates used for generation.

## How to Run

1.  Open a terminal in this directory.
2.  Run the watcher script:
    ```bash
    python scripts/watcher.py
    ```
3.  Drop an APK file (e.g., `FitnessTracker.apk`) into the `apks/` folder.
4.  Drop a corresponding image (e.g., `FitnessTracker.png`) into the `images/` folder.
5.  Wait a few seconds for Ollama to generate professional content.
6.  Open `site/index.html` in your browser to see the latest drops!

## Features

- **Professional Design**: Premium CSS with dark mode and smooth animations.
- **AI-Powered**: Uses `llama3` to write professional descriptions, catchphrases, and feature lists.
- **Fully Automated**: Adding a file automatically updates the catalog and creates a unique page for the app.
