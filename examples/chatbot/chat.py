"""Step 2.3: keep conversation history; /new starts fresh."""
import os
from pathlib import Path
import sys

from dotenv import load_dotenv
from openai import APIError, AuthenticationError, OpenAI, RateLimitError


def main():
    load_dotenv(Path(__file__).with_name(".env"), override=False)
    print("Type /new to start fresh or /exit to quit. This run remembers completed exchanges.")
    # shortcut: keep full history; add a context budget before supporting long chats.
    history = []

    while True:
        try:
            message = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            return 0

        if message == "/exit":
            print("Goodbye.")
            return 0
        if message == "/new":
            history.clear()
            print("New conversation started.")
            continue
        if not message:
            print("Please enter a message.", file=sys.stderr)
            continue
        if send_message(message, history):
            return 1


def send_message(message, history):
    if not os.environ.get("OPENAI_API_KEY", "").strip():
        print("Set OPENAI_API_KEY in .env or your terminal first.", file=sys.stderr)
        return 1

    model = os.environ.get("OPENAI_MODEL", "gpt-6.2-sol")
    user_message = {"role": "user", "content": message}
    try:
        with OpenAI(timeout=60.0, max_retries=0) as client:
            response = client.responses.create(
                model=model,
                instructions="You are a helpful assistant. Use clear, plain language.",
                input=history + [user_message],
                max_output_tokens=4096,
                store=False,
            )
    except AuthenticationError:
        print("The API rejected the key. Check OPENAI_API_KEY.", file=sys.stderr)
        return 1
    except RateLimitError as error:
        account_errors = {
            "credit_balance_exhausted": "API credits are exhausted. Check your API billing balance.",
            "organization_spend_limit_exceeded": "The organization spend limit was reached. Check organization limits.",
            "project_spend_limit_exceeded": "The project spend limit was reached. Check project settings.",
            "organization_usage_limit_exceeded": "The organization usage limit was reached. Check approved usage limits.",
            "insufficient_quota": "API quota is unavailable. Check API credits and account limits.",
        }
        reason = account_errors.get(error.code)
        if reason is None and error.type == "insufficient_quota":
            reason = "API quota is unavailable. Check API credits and account limits."
        if reason:
            print(f"{reason} Retrying will not fix this until the account limit is resolved.",
                  file=sys.stderr)
        elif error.code in {"rate_limit_exceeded", "slow_down"} or error.type == "rate_limit_error":
            print("API request rate limit reached. Wait before retrying and reduce request frequency.",
                  file=sys.stderr)
        else:
            print("The API returned HTTP 429. Check API credits and account limits; "
                  "a temporary request rate limit is also possible.", file=sys.stderr)
        return 1
    except APIError as error:
        print(f"Request failed ({type(error).__name__}). Check your connection, "
              "model access, and API account; then try again.", file=sys.stderr)
        return 1

    if response.status != "completed":
        print(f"The response is {response.status}; it is not a finished answer.",
              file=sys.stderr)
        return 1
    if not response.output_text.strip():
        print("The response contained no text answer.", file=sys.stderr)
        return 1

    history.extend([user_message, *response.output])
    print(f"\nAssistant: {response.output_text}")
    if response.usage:
        print(f"\nUsage: {response.usage.input_tokens} input / "
              f"{response.usage.output_tokens} output tokens ({model}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
