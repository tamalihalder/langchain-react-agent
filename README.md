# LangChain ReAct Agent

A local, fully offline AI agent built with LangChain and LangGraph. It uses the ReAct (Reason + Act) pattern to think through problems and use tools to answer questions.

**No paid API keys required** — runs on a local LLM via Ollama.

## What it can do

| Tool | Description |
|------|-------------|
| Web Search | Searches the web using DuckDuckGo |
| Calculator | Evaluates math expressions |
| File Reader | Reads any local text file |

## Prerequisites

- Python 3.10 or higher
- At least 8GB RAM (for the 8B model) or 4GB RAM (for the 3B model)

---

## Setup

### Step 1 — Install Ollama

Download and install Ollama from https://ollama.com

After installation, open a terminal and pull the LLM model:

```bash
ollama pull llama3.1:8b
```

> This downloads ~4.7GB. It only needs to be done once.
> If you have less than 8GB RAM, use the smaller model instead:
> ```bash
> ollama pull llama3.2:3b
> ```
> Then update line 5 in `agent.py`:
> ```python
> llm = ChatOllama(model="llama3.2:3b", temperature=0)
> ```

### Step 2 — Clone or navigate to the project folder

```bash
cd path/to/langchain-react-agent
```

### Step 3 — Create a virtual environment

```bash
python -m venv venv
```

Activate it:

- **Windows:**
  ```bash
  .\venv\Scripts\activate
  ```
- **Mac/Linux:**
  ```bash
  source venv/bin/activate
  ```

You should see `(venv)` at the start of your terminal prompt.

### Step 4 — Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5 — Make sure Ollama is running

Ollama runs as a background service. Verify it's active:

```bash
ollama list
```

You should see `llama3.1:8b` (or your chosen model) in the list. If Ollama isn't running, start it:

```bash
ollama serve
```

---

## Running the Agent

```bash
python agent.py
```

The agent will process the query defined at the bottom of `agent.py` and print its reasoning steps and final answer.

---

## Trying Different Queries

Open `agent.py` and edit the query at the bottom of the file:

```python
if __name__ == "__main__":
    run("Your question here")
```

### Example queries to try

```python
# Web search + math
run("What is the current population of Japan? Calculate 10% of that number.")

# Web search only
run("What are the top 3 AI frameworks in 2025?")

# Math only
run("What is 15% tip on a $84.50 restaurant bill?")

# Read a local file
run("Read the file notes.txt and give me a summary.")
```

---

## Project Structure

```
langchain-react-agent/
├── agent.py          # Main agent — LLM, tools, and run logic
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

## How It Works

The agent follows the **ReAct** loop:

1. **Reason** — The LLM thinks about what to do next
2. **Act** — It calls a tool with specific inputs
3. **Observe** — It reads the tool's output
4. **Repeat** — Until it has enough info to answer

LangGraph's `create_react_agent` handles this loop automatically.

---

## Troubleshooting

**`ollama: command not found`**
Ollama is not installed or not in your PATH. Re-install from https://ollama.com

**`Connection refused` when running agent.py**
Ollama is not running. Start it with `ollama serve` in a separate terminal.

**Agent gives poor results or ignores tools**
Try the smaller/larger model or set `temperature=0` (already set by default) for more deterministic behavior.

**`ModuleNotFoundError`**
Your virtual environment is not activated. Run `.\venv\Scripts\activate` (Windows) first.
