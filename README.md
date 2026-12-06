# Gemini Agent for APIs

A minimal Python command-line chatbot, built with [Agno](https://github.com/agno-agi/agno) and Google Gemini, that calls an HTTP API to help users find the right service provider.

## Overview

This project contains a single script, `Agent.py`, which builds an Agno `Agent` backed by a Google Gemini model and gives it a tool that can send HTTP requests to an API you configure. The agent runs as an interactive chat in your terminal.

The agent's built-in instructions (in Portuguese in the source) tell it to act as a chatbot that helps users quickly find which service provider, listed at the API's `/providers` endpoint, is the best fit for the service they need.

### Features

- Interactive terminal chat with streamed responses (`agent.cli_app(stream=True)`).
- Google Gemini model through Agno's `Gemini` model class (default model ID: `gemini-flash-latest`).
- HTTP access to an external API through Agno's `CustomApiTools`, with `enable_make_request=True`, so the model can make requests against a configurable base URL.
- Responses formatted as Markdown (`markdown=True`).
- Configuration loaded from a local `.env` file through `python-dotenv`.

## How it works

1. `build_agent()` loads environment variables from `.env`.
2. It creates a `Gemini` model with `GEMINI_API_KEY`.
3. It creates a `CustomApiTools` tool whose `base_url` is `API_ROUTE_URL`.
4. It returns an `Agent` that uses that model, the tool, Markdown output and the provider-matching instructions.
5. `main()` starts the interactive CLI loop. When you send a message, the model may call the API tool (for example, to read `/providers`) and then answers from the results.

## Tech stack

| Component | Package (version pinned in `requirements.txt`) |
| --- | --- |
| Agent framework | `agno==2.3.2` |
| LLM SDK | `google-genai==1.52.0` |
| Environment loading | `python-dotenv==1.2.1` |
| HTTP clients (used by tools/SDKs) | `requests==2.32.5`, `httpx==0.28.1` |

See `requirements.txt` for the full list of pinned dependencies.

## Prerequisites

- Python 3. The original README listed Python 3.8 or later. Some pinned dependencies may need a newer version, so a current Python 3 release is recommended.
- A Google Gemini API key.
- A running HTTP API for the agent to query. The instructions expect it to expose a `/providers` endpoint.

## Installation

Clone the repository:

```bash
git clone https://github.com/JoaoOLMdev/Gemini-Agent-for-apis.git
cd Gemini-Agent-for-apis
```

Create and activate a virtual environment.

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

The script reads its settings from environment variables, usually through a `.env` file in the project root. `.env` and `.env.*` are listed in `.gitignore`, so your keys are not committed.

| Variable | Required | Description |
| --- | --- | --- |
| `GEMINI_API_KEY` | Yes | Your Google Gemini API key, passed to the `Gemini` model. |
| `API_ROUTE_URL` | Yes | Base URL of the API the agent will call, passed to `CustomApiTools` as `base_url`. |

Example `.env`:

```env
GEMINI_API_KEY=your-gemini-api-key-here
API_ROUTE_URL=http://127.0.0.1:8000/api
```

> Note: earlier versions of this README used `AI_API_KEY` and `API_URL`. The code reads `GEMINI_API_KEY` and `API_ROUTE_URL`, so use those names.

## Usage

Start the agent:

```bash
python Agent.py
```

This opens an interactive chat in the terminal. Describe the service you need, for example:

```text
I need someone to fix a leaking kitchen faucet this week. Who is the best option?
```

The agent can query your API (for example, `GET {API_ROUTE_URL}/providers`) and suggest the provider that best matches your request. How well it does depends on what your API returns.

### Changing the model

`build_agent()` takes an optional `model_id` argument (default `"gemini-flash-latest"`). To use another Gemini model, change the call in `main()`:

```python
agent = build_agent(model_id="<another-gemini-model-id>")
```

## Project structure

```text
Gemini-Agent-for-apis/
├── Agent.py           # Agent definition (build_agent) and CLI entry point (main)
├── requirements.txt   # Pinned Python dependencies
├── .gitignore         # Ignores virtual envs, .env files, caches, etc.
└── README.md
```

## Limitations and notes

- The agent's instructions are hard-coded in `Agent.py` and are specific to the provider-matching use case and the `/providers` endpoint. Edit them to fit other APIs.
- `CustomApiTools` is created with `enable_make_request=True`, which lets the model send HTTP requests to `API_ROUTE_URL`. Only point it at APIs you trust the model to call.
- There are no tests, no authentication headers for the target API, and no persistent conversation memory beyond the current CLI session.
- After the interactive CLI session ends, `main()` also calls `agent.print_response(stream=True)` without a message. This looks unintended.
- `requirements.txt` is saved as UTF-16 (likely from `pip freeze > requirements.txt` in Windows PowerShell). Recent versions of pip read it, but some other tools may not. Re-save it as UTF-8 if you run into problems.
- No license file is included in this repository.
