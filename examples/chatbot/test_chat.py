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
                 key="test-only", model="test-model", env_file=None, inputs=None, history=None):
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
        def make_client(**settings):
            return OpenAI(api_key="test-only", **settings,
                          http_client=httpx2.Client(transport=httpx2.MockTransport(respond)))

        with tempfile.TemporaryDirectory() as folder:
            if env_file is not None:
                Path(folder, ".env").write_text(env_file)
            with (
                patch.dict(os.environ, environment, clear=True),
                patch("chat.__file__", str(Path(folder, "chat.py"))),
                patch("builtins.input", side_effect=inputs if inputs is not None else [prompt, "/exit"]),
                patch("chat.OpenAI", side_effect=make_client),
                contextlib.redirect_stdout(stdout),
                contextlib.redirect_stderr(stderr),
            ):
                code = chat.main() if history is None else chat.send_message(prompt, history)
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
        self.assertEqual(requests[0]["input"],
                         [{"role": "user", "content": "Explain an API."}])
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
        self.assertEqual(code, 0)
        self.assertEqual(requests, [])
        self.assertIn("message", err.lower())

    def test_second_request_includes_the_first_exchange(self):
        code, out, err, requests = self.run_chat(
            body=self.response(), inputs=["Explain an API.", "Explain an SDK.", "/exit"])
        self.assertEqual(code, 0, err)
        self.assertEqual(len(requests), 2)
        self.assertEqual(requests[0]["input"],
                         [{"role": "user", "content": "Explain an API."}])
        self.assertEqual(requests[1]["input"][0],
                         {"role": "user", "content": "Explain an API."})
        self.assertEqual(requests[1]["input"][1]["role"], "assistant")
        self.assertEqual(requests[1]["input"][1]["content"][0]["text"],
                         "An API lets programs communicate.")
        self.assertEqual(requests[1]["input"][2],
                         {"role": "user", "content": "Explain an SDK."})
        self.assertEqual(out.count("Assistant:"), 2)

    def test_history_preserves_reasoning_items_and_assistant_phase(self):
        body = self.response()
        body["output"][0]["phase"] = "final_answer"
        body["output"].insert(0, {"id": "rs_test", "type": "reasoning",
                                  "summary": [], "encrypted_content": "test-opaque"})
        code, out, err, requests = self.run_chat(
            body=body, inputs=["Explain an API.", "Give an example.", "/exit"])
        self.assertEqual(code, 0, err)
        self.assertEqual(len(requests), 2)
        replay = requests[1]["input"]
        self.assertIsInstance(replay, list)
        self.assertEqual(len(replay), 4)
        self.assertEqual(replay[1]["type"], "reasoning")
        self.assertEqual(replay[1]["encrypted_content"], "test-opaque")
        self.assertEqual(replay[2]["phase"], "final_answer")
        self.assertEqual(replay[3], {"role": "user", "content": "Give an example."})

    def test_new_run_starts_without_previous_history(self):
        self.run_chat(body=self.response())
        code, out, err, requests = self.run_chat(prompt="A new topic.", body=self.response())
        self.assertEqual(code, 0, err)
        self.assertEqual(requests[0]["input"],
                         [{"role": "user", "content": "A new topic."}])

    def test_new_command_clears_history_before_the_next_request(self):
        code, out, err, requests = self.run_chat(
            body=self.response(),
            inputs=["Explain an API.", "  /new  ", "A new topic.", "/exit"])
        self.assertEqual(code, 0, err)
        self.assertEqual(len(requests), 2)
        self.assertEqual(requests[1]["input"],
                         [{"role": "user", "content": "A new topic."}])
        self.assertEqual(out.count("Assistant:"), 2)

    def test_new_command_makes_no_request_even_without_a_key(self):
        code, out, err, requests = self.run_chat(inputs=["/new", "/exit"], key=None)
        self.assertEqual(code, 0)
        self.assertEqual(requests, [])
        self.assertIn("new conversation", out.lower())
        self.assertEqual(err, "")

    def test_failed_exchange_does_not_change_history(self):
        cases = [(401, {"error": {"message": "rejected", "code": "invalid_api_key"}}),
                 (200, self.response("Partial", "incomplete")),
                 (200, self.response(""))]
        for status, body in cases:
            with self.subTest(status=status, body=body):
                previous = [{"role": "user", "content": "An earlier question."},
                            {"role": "assistant", "content": "An earlier answer."}]
                history = previous.copy()
                code, out, err, requests = self.run_chat(
                    status=status, body=body, history=history)
                self.assertNotEqual(code, 0)
                self.assertEqual(history, previous)

    def test_exit_makes_no_request_even_without_a_key(self):
        code, out, err, requests = self.run_chat(inputs=["  /exit  "], key=None)
        self.assertEqual(code, 0)
        self.assertEqual(requests, [])
        self.assertEqual(err, "")

    def test_blank_input_allows_a_later_message(self):
        code, out, err, requests = self.run_chat(
            body=self.response(), inputs=["   ", "Explain an API.", "/exit"])
        self.assertEqual(code, 0)
        self.assertEqual(len(requests), 1)
        self.assertEqual(requests[0]["input"],
                         [{"role": "user", "content": "Explain an API."}])
        self.assertIn("Assistant:", out)

    def test_end_of_input_and_interrupt_exit_cleanly(self):
        for ending in (EOFError, KeyboardInterrupt):
            with self.subTest(ending=ending.__name__):
                code, out, err, requests = self.run_chat(inputs=[ending])
                self.assertEqual(code, 0)
                self.assertEqual(requests, [])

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
