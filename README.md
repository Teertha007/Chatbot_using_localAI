# Chatbot (PyQt6 + OpenAI)

Simple desktop chatbot using PyQt6 and OpenAI Chat Completions API (openai==0.28).

Quick start

1) Create and activate a virtual environment

```powershell
# Windows (PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2) Install dependencies

```powershell
pip install -U pip
pip install openai==0.28 pyqt6>=6.9.1
# or, using the project metadata
pip install .
```

3) Set your OpenAI API key in the environment

```powershell
# PowerShell
$env:OPENAI_API_KEY = "sk-..."
```

```cmd
:: Command Prompt
set OPENAI_API_KEY=sk-...
```

4) Run the app

```powershell
python main.py
```

Notes
- The app reads the API key from the OPENAI_API_KEY environment variable. Never hardcode secrets.
- The UI performs API calls on a background thread so it stays responsive.
- If the key is missing, the app shows a concise error in the chat instead of crashing.

Troubleshooting
- Error: Invalid URL (POST /v1/engines/gpt-3.5-turbo/chat/completions)
  - Cause: using engine instead of model and/or wrong parameter names.
  - Fix: This project uses openai.ChatCompletion.create with model and messages, which is correct for openai==0.28.
- If you still see errors, confirm:
  - OPENAI_API_KEY is set in your current shell.
  - You’re online and your key has access to the selected model (default: gpt-3.5-turbo).
  - You have openai==0.28 installed (pip show openai).

