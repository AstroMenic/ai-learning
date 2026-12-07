"""Phase 1: one message in, one model response out."""
import os
from pathlib import Path
import sys

from dotenv import load_dotenv
from openai import APIError, AuthenticationError, OpenAI, RateLimitError


def main():
    load_dotenv(Path(__file__).with_name(".env"), override=False)

    try:
        message = input("You: ").strip()
    except (EOFError, KeyboardInterrupt):
        print("\nNo message sent.", file=sys.stderr)
        return 1

    if not message:
        print("Please enter a message.", file=sys.stderr)
        return 1
    if not os.environ.get("OPENAI_API_KEY", "").strip():
        print("Set OPENAI_API_KEY in .env or your terminal first.", file=sys.stderr)
        return 1

    model = os.environ.get("OPENAI_MODEL", "gpt-6.2-sol")
    try:
        with OpenAI(timeout=60.0, max_retries=0) as client:
            response = client.responses.create(
                model=model,
                instructions="You are a helpful assistant. Use clear, plain language.",
                input=message,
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

    print(f"\nAssistant: {response.output_text}")
    if response.usage:
        print(f"\nUsage: {response.usage.input_tokens} input / "
              f"{response.usage.output_tokens} output tokens ({model}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
