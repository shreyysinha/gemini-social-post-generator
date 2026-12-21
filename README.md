# Gemini Social Post Generator

A small local web app that generates a tweet and a LinkedIn post about a topic. It uses LangChain's `RunnableParallel` to run both prompt chains concurrently and Gemini to write the drafts.

The app only displays drafts. It does not publish to social media.

## Requirements

- Python 3.10 or newer
- A Gemini API key

## Setup

From this project directory, create and activate a virtual environment, then install the dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Create a local `.env` file from the example and add your Gemini API key:

```powershell
Copy-Item .env.example .env
```

Edit `.env` and set `GEMINI_API_KEY` to your own key. Do not commit `.env`; it is excluded by `.gitignore`.

## Run locally

```powershell
python runnable_parallel.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000), enter a topic, and select **Generate posts**. Stop the local server with `Ctrl+C` in the terminal.

## Project files

- `runnable_parallel.py` - Flask local web server and parallel Gemini chains.
- `templates/index.html` - Topic form and generated-post display.
- `static/style.css` - Page styling.
- `requirements.txt` - Python dependencies.
- `.env.example` - Safe template for local API-key configuration.
