"""Offline checks: real SDK, simulated HTTP responses, no paid requests."""
import contextlib
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import httpx2
from openai import OpenAI
import chat


class ChatTests(unittest.TestCase):
    def run_chat(self, prompt="Explain an API.", body=None, status=200,
                 key="test-only", model="test-model", env_file=None):
        requests = []

        def respond(request):
            requests.append(json.loads(request.content))
            return httpx2.Response(status, json=body)

        environment = {}
        if key is not None:
            environment["OPENAI_API_KEY"] = key
        if model is not None:
            environment["OPENAI_MODEL"] = model
        stdout, stderr = io.StringIO(), io.StringIO()
        with (
            tempfile.TemporaryDirectory() as folder,
            OpenAI(api_key="test-only", max_retries=0,
                   http_client=httpx2.Client(transport=httpx2.MockTransport(respond))) as client,
        ):
            if env_file is not None:
                Path(folder, ".env").write_text(env_file)
            with (
                patch.dict(os.environ, environment, clear=True),
                patch("chat.__file__", str(Path(folder, "chat.py"))),
                patch("builtins.input", return_value=prompt),
                patch("chat.OpenAI", return_value=client),
                contextlib.redirect_stdout(stdout),
                contextlib.redirect_stderr(stderr),
            ):
                code = chat.main()
        return code, stdout.getvalue(), stderr.getvalue(), requests

    @staticmethod
    def response(text="An API lets programs communicate.", status="completed"):
        return {
            "id": "resp_test", "object": "response", "created_at": 0,
            "model": "test-model", "status": status, "error": None,
            "incomplete_details": {"reason": "max_output_tokens"} if status == "incomplete" else None,
            "output": [{"id": "msg_test", "type": "message", "role": "assistant",
                        "status": "completed", "content": [{"type": "output_text", "text": text,
                                                               "annotations": []}]}],
            "usage": {"input_tokens": 12, "output_tokens": 8, "total_tokens": 20,
                      "input_tokens_details": {"cached_tokens": 0},
                      "output_tokens_details": {"reasoning_tokens": 0}},
        }

    def test_displays_reply_and_usage_and_sends_user_input(self):
        code, out, err, requests = self.run_chat(body=self.response())
        self.assertEqual(code, 0)
        self.assertIn("An API lets programs communicate.", out)
        self.assertIn("12 input", out)
        self.assertIn("8 output", out)
        self.assertEqual(err, "")
        self.assertEqual(len(requests), 1)
        self.assertEqual(requests[0]["input"], "Explain an API.")
        self.assertEqual(requests[0]["model"], "test-model")
        self.assertFalse(requests[0]["store"])

    def test_loads_env_beside_script_from_a_different_working_directory(self):
        code, out, err, requests = self.run_chat(
            body=self.response(), key=None, model=None,
            env_file="OPENAI_API_KEY=file-test-key\nOPENAI_MODEL=file-model\n")
        self.assertEqual(code, 0, err)
        self.assertIn("An API lets programs communicate.", out)
        self.assertEqual(requests[0]["model"], "file-model")

    def test_terminal_configuration_takes_precedence_over_env_file(self):
        code, out, err, requests = self.run_chat(
            body=self.response(), model="terminal-model",
            env_file="OPENAI_API_KEY=file-test-key\nOPENAI_MODEL=file-model\n")
        self.assertEqual(code, 0, err)
        self.assertEqual(requests[0]["model"], "terminal-model")

    def test_blank_input_makes_no_request(self):
        code, out, err, requests = self.run_chat(prompt="   ")
        self.assertNotEqual(code, 0)
        self.assertEqual(requests, [])
        self.assertIn("message", err.lower())

    def test_missing_key_makes_no_request(self):
        code, out, err, requests = self.run_chat(key="")
        self.assertNotEqual(code, 0)
        self.assertEqual(requests, [])
        self.assertIn("OPENAI_API_KEY", err)

    def test_auth_failure_is_readable_and_does_not_print_provider_body(self):
        code, out, err, requests = self.run_chat(status=401, body={
            "error": {"message": "sensitive-provider-detail", "type": "invalid_request_error", "code": "invalid_api_key"}})
        self.assertNotEqual(code, 0)
        self.assertIn("key", err.lower())
        self.assertNotIn("sensitive-provider-detail", out + err)

    def test_quota_errors_explain_the_account_limit_without_retrying(self):
        cases = [
            ("credit_balance_exhausted", "credits"),
            ("organization_spend_limit_exceeded", "organization spend"),
            ("project_spend_limit_exceeded", "project spend"),
            ("organization_usage_limit_exceeded", "usage limit"),
            ("insufficient_quota", "quota"),
        ]
        for error_code, expected in cases:
            with self.subTest(code=error_code):
                code, out, err, requests = self.run_chat(status=429, body={
                    "error": {"message": "private-provider-detail", "type": "insufficient_quota",
                              "code": error_code}})
                self.assertNotEqual(code, 0)
                self.assertIn(expected, err.lower())
                self.assertIn("retrying will not", err.lower())
                self.assertEqual(len(requests), 1)
                self.assertNotIn("private-provider-detail", out + err)

    def test_temporary_rate_limit_suggests_waiting(self):
        code, out, err, requests = self.run_chat(status=429, body={
            "error": {"message": "private-provider-detail", "type": "rate_limit_error",
                      "code": "rate_limit_exceeded"}})
        self.assertNotEqual(code, 0)
        self.assertIn("wait", err.lower())
        self.assertNotIn("retrying will not", err.lower())
        self.assertEqual(len(requests), 1)

    def test_unknown_429_does_not_claim_a_specific_cause(self):
        code, out, err, requests = self.run_chat(status=429, body={
            "error": {"message": "private-provider-detail", "type": "unknown", "code": None}})
        self.assertNotEqual(code, 0)
        self.assertIn("429", err)
        self.assertIn("credits", err.lower())
        self.assertIn("rate", err.lower())
        self.assertNotIn("private-provider-detail", out + err)

    def test_incomplete_output_is_not_presented_as_finished(self):
        code, out, err, requests = self.run_chat(body=self.response("Partial answer", "incomplete"))
        self.assertNotEqual(code, 0)
        self.assertNotIn("Partial answer", out)
        self.assertIn("incomplete", err.lower())

    def test_empty_text_is_not_a_success(self):
        code, out, err, requests = self.run_chat(body=self.response(""))
        self.assertNotEqual(code, 0)
        self.assertIn("text", err.lower())


if __name__ == "__main__":
    unittest.main()
