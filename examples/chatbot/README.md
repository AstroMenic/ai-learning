# Chatbot · phase 1

One message in, one reply out. Each run starts fresh. Read the illustrated [guide](../../notes/building-a-chatbot.html) for the request flow, code explanation, exercises, and troubleshooting.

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

At `You:`, enter a message and press Return. The program prints the reply and token usage, then exits. In the default setup, your message goes to OpenAI. It does not preserve a conversation or execute generated code.

For exercises and help with failed requests, see [Try it](../../notes/building-a-chatbot.html#try-it) and [Limits and troubleshooting](../../notes/building-a-chatbot.html#limits).

## Offline checks

From the repository root, with the environment active:

```sh
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s examples/chatbot -v
```

The eleven tests use the real SDK with simulated HTTP responses and dummy credentials. They make no paid calls and do not verify live model access or answer quality. When finished, run `deactivate` to leave the virtual environment.
