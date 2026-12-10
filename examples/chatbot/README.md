# Chatbot · Step 2.3: start a new conversation

Send several messages in one run. Earlier completed exchanges are included with each follow-up; typing `/new` or restarting clears the history. Read the illustrated [guide](../../notes/building-a-chatbot.html) for the request flow, code explanation, exercises, and troubleshooting.

## Requirements

- Python 3.10 or newer.
- An OpenAI API account, an API key, available credits, and access to the selected model.
- An internet connection for a live request.

## Set up

From the repository root, in a macOS/Linux terminal:

```sh
cd examples/chatbot
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp -n .env.example .env
```

The copy command preserves an existing `.env`. Create a key in the [API dashboard](https://platform.openai.com/api-keys), then edit `.env` locally:

```dotenv
OPENAI_API_KEY=your-key-here
OPENAI_MODEL=gpt-6.2-sol
```

`.env` is ignored by Git. Never put a real key in `.env.example`, source code, screenshots, or a commit. Existing terminal variables override the file; see the guide's [configuration explanation](../../notes/building-a-chatbot.html#setup) if settings behave unexpectedly.

## Run

```sh
python chat.py
```

At `You:`, enter a message and press Return. The program prints the reply and token usage, then asks for another message. Type `/new` to clear history and keep chatting, or `/exit` to finish. Blank input lets you try again; request failures stop with a diagnostic. In the default setup, your message goes to OpenAI. History stays in memory for this run; it is not saved to disk. The program does not execute generated code.

For exercises and help with failed requests, see [Try it](../../notes/building-a-chatbot.html#try-it) and [Limits and troubleshooting](../../notes/building-a-chatbot.html#limits).

## Offline checks

From the repository root, with the environment active:

```sh
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s examples/chatbot -v
```

The twenty tests use the real SDK with simulated HTTP responses and dummy credentials. They make no paid calls and do not verify live model access or answer quality. When finished, run `deactivate` to leave the virtual environment.

## Build checkpoints

- [Phase 1: one request](https://github.com/AstroMenic/ai-learning/tree/a4426bcaab3fa01a120b5e83604cb2d598406be4/examples/chatbot).
- [Step 2.1: try the terminal loop](../../notes/building-a-chatbot.html#terminal-loop). This is the earlier loop-only step.
- [Step 2.2: try a follow-up](../../notes/building-a-chatbot.html#conversation-history). This is the history step.
- [Step 2.3: clear history with /new](../../notes/building-a-chatbot.html#new-conversation). [Runnable code and setup checkpoint](https://github.com/AstroMenic/ai-learning/tree/3f218b22de5d15cc235dd65508453dbd03da48b7/examples/chatbot).
