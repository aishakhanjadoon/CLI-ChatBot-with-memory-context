# CLI Chatbot

A simple Python chat script that works with either **OpenAI** or a local **Ollama** model. It also lets you save, load, and summarize your chat history.

## What You Need

1. **Python 3** installed on your computer.
2. **Ollama** installed (if you want to run models locally), **or** an **OpenAI API key** (if you want to use OpenAI).

## Step-by-Step Setup

### 1. Put the files in a folder

Create a folder and place your script inside it:

```text
chatbot/
  chatbot.py
  .env          # only needed for OpenAI
```

### 2. Create and activate a virtual environment

Open a terminal inside your `chatbot` folder and create a virtual environment:

```bash
python -m venv .venv
```

*(On Linux/macOS, you may need `python3 -m venv .venv`.)*

Now activate it:

* **Windows (PowerShell):**

  ```powershell
  .venv\Scripts\Activate.ps1
  ```

* **Windows (Command Prompt):**

  ```cmd
  .venv\Scripts\activate.bat
  ```

* **Linux / macOS:**

  ```bash
  source .venv/bin/activate
  ```

You should see `(.venv)` at the start of your terminal line.

### 3. Install the Python packages

With the virtual environment active, install the required packages:

```bash
pip install openai python-dotenv
```

### 4. Set up your provider

* **Option A: Ollama (local / free)**
  1. Start Ollama.
  2. Download the model used in the script:

     ```bash
     ollama pull phi4-mini:latest
     ```

* **Option B: OpenAI (cloud)**
  1. Create a file named `.env` in the same folder as `chatbot.py`.
  2. Add your API key:

     ```env
     OPENAI_API_KEY="your_api_key_here"
     ```

### 5. Run the script

With the virtual environment still active, run:

```bash
python chatbot.py
```

When you're done, you can leave the virtual environment by running:

```bash
deactivate
```

## How to Use It

1. Choose your client when prompted:
   * `1` for OpenAI (`gpt-4o-mini`)
   * `2` for Ollama (`phi4-mini:latest`)
2. Type your message and press **Enter**.
3. Use these commands anytime:
   * `save` — saves the chat to `conversation.json`
   * `load` — loads the chat from `conversation.json`
   * `summarize` — shortens older messages while keeping the system prompt and recent replies
   * `quit` — closes the program

## Quick Troubleshooting

* **404 or connection error with Ollama:** Make sure Ollama is running and `phi4-mini:latest` is downloaded (`ollama list`).
* **OpenAI auth error:** Check that `.env` is in the same folder and `OPENAI_API_KEY` has no typos.
* **ModuleNotFoundError:** Make sure your virtual environment is active (`(.venv)` is showing) before running `python chatbot.py`.
* **Laptop freezes on local models:** Close heavy apps first or switch to a smaller Ollama model.
