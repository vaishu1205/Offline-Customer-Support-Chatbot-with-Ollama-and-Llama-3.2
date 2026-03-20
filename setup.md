# Setup Guide

## Prerequisites

- Windows 10 or later
- Python 3.9 or later
- Git installed
- At least 4GB of free RAM
- At least 3GB of free disk space

## Step 1: Install Ollama

Download the Ollama installer for Windows from the official website:

```
https://ollama.com/download/windows
```

Run the installer and follow the on-screen instructions. Once installed, Ollama will run as a background service and appear in the system tray.

## Step 2: Verify Ollama Installation

Open Command Prompt and run:

```
ollama --version
```

You should see a version number such as `ollama version is 0.18.0`.

## Step 3: Pull the Llama 3.2 3B Model

In Command Prompt, run:

```
ollama pull llama3.2:3b
```

This will download the model, which is approximately 2GB in size. Wait for the download to complete fully.

## Step 4: Clone the Repository

```
git clone <your-repository-url>
cd offline-chatbot
```

## Step 5: Create and Activate a Virtual Environment

```
python -m venv venv
venv\Scripts\activate
```

You should see `(venv)` at the start of your command prompt line.

## Step 6: Install Required Python Libraries

```
pip install requests datasets
```

## Step 7: Run the Chatbot

Make sure Ollama is running in the background (check the system tray). Then run:

```
python chatbot.py
```

The script will process all 20 queries using both zero-shot and one-shot prompting methods. Progress will be printed to the terminal. Once complete, results will be saved to `eval/results.md`.

## Project Structure

```
offline-chatbot/
├── prompts/
│   ├── zero_shot_template.txt
│   └── one_shot_template.txt
├── eval/
│   └── results.md
├── chatbot.py
├── setup.md
├── report.md
└── README.md
```

## Notes

- The model runs entirely on your local machine. No data is sent to the internet during inference.
- Response generation may take several seconds per query when running on CPU. This is expected behaviour.
- If you encounter a connection error, ensure Ollama is running by checking the system tray icon.
