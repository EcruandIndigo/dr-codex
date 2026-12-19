"""Offline fixtures for the documented Codex command-hook wire contract."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1] / "plugins" / "dr-codex"
SCRIPT = ROOT / "hooks" / "lifecycle.py"
SESSION = "test-session-opaque"
TURN = "test-turn-opaque"
CWD = "/redacted/unique-project-name"
SECRET = "fixture-secret-do-not-store"


class HookFixtures(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.data = self.root / "data"
        self.data.mkdir(mode=0o700)

    def call(self, event, payload=None, raw=None, root=None):
        env = {k: v for k, v in os.environ.items() if k != "PLUGIN_DATA"}
        if root is not False:
            env["PLUGIN_DATA"] = str(root or self.data)
        record = {"session_id": SESSION, "turn_id": TURN,
                  "cwd": CWD, "hook_event_name": event,
                  "transcript_path": str(self.root / "do-not-open")}
        record.update(payload or {})
        run = subprocess.run([sys.executable, "-B", str(SCRIPT), event],
                             input=raw if raw is not None else json.dumps(record),
                             env=env, capture_output=True, text=True, check=True)
        self.assertEqual(run.stderr, "")
        result = json.loads(run.stdout)
        self.assertFalse(set(result) - {"hookSpecificOutput"})
        if result:
            specific = result["hookSpecificOutput"]
            self.assertEqual(specific["hookEventName"], event)
            self.assertLess(len(specific["additionalContext"]), 330)
        self.assertNotIn(SECRET, run.stdout)
        self.assertNotIn(CWD, run.stdout)
        return result.get("hookSpecificOutput", {}).get("additionalContext", "")

    def prompt(self, text="Review this portion", **fields):
        return self.call("UserPromptSubmit", {"prompt": text, **fields})

    def bash(self, identifier, response, **fields):
        return self.call("PostToolUse", {"tool_name": "Bash", "tool_use_id": identifier,
                                       "tool_response": response,
                                       "tool_input": {"command": SECRET}, **fields})

    def test_registered_events_and_nonblocking_shell_execution(self):
        hooks = json.loads((ROOT / "hooks/hooks.json").read_text())["hooks"]
        self.assertEqual(set(hooks), {"SessionStart", "UserPromptSubmit", "PostToolUse", "Stop"})
        for event, groups in hooks.items():
            command = groups[0]["hooks"][0]["command"]
            self.assertIn('"${PLUGIN_ROOT}/hooks/lifecycle.py"', command)
            self.assertTrue(command.endswith(event))

    def test_explicit_override_precedes_ordinary_cues(self):
        prompt = "Dr. Codex persona: Curator\nPlan the feature. " + SECRET
        out = self.prompt(prompt)
        self.assertIn("Curator", out)
        self.assertNotIn("Explorer", out)
        for i in range(3):
            self.assertEqual(self.bash(str(i), {"exit_code": 1}), "")

    def test_explicit_idle_and_weekend_roles_are_presentations_not_events(self):
        for role in ("Night Watchman", "Vacationer"):
            out = self.prompt(f"Dr. Codex persona: {role}", turn_id=role)
            self.assertIn(role, out)
            self.assertIn("does not establish an idle or weekend event", out)

    def test_ordinary_and_quoted_prompt_do_not_assign_persona(self):
        for prompt in ("Fix this typo", '"Dr. Codex persona: Architect"', "Dr. Codex persona: Unsupported"):
            self.assertEqual(self.prompt(prompt), "")
        self.assertIn("Explorer", self.prompt("Help me plan this project"))
        self.assertIn("Architect", self.prompt("Review the architecture boundaries"))
        self.assertIn("Curator", self.prompt("Find a skill for this"))
        self.assertIn("Debugger", self.prompt("Debug this repeated failure"))
        self.assertIn("Trail Guide", self.prompt("Resume the implementation"))

    def test_resume_hint_does_not_claim_user_activity(self):
        self.assertEqual(self.call("SessionStart", {"source": "startup"}), "")
        self.assertEqual(self.call("SessionStart", {"source": "fork"}), "")
        self.assertIn("If the user requests a resume", self.call("SessionStart", {"source": "resume"}))

    def test_only_one_bounded_repeated_failure_hint(self):
        self.prompt()
        self.assertEqual(self.bash("t1", {"exit_code": 1}), "")
        self.assertEqual(self.bash("t1", {"exit_code": 1}), "")
        self.assertEqual(self.bash("t2", {"exit_code": 2}), "")
        self.assertIn("Debugger", self.bash("t3", {"exit_code": 1}))
        self.assertEqual(self.bash("t4", {"exit_code": 1}), "")

    def test_flat_stdout_boolean_and_ambiguous_payloads_not_failures(self):
        self.prompt()
        for i, output in enumerate(("exit code: 1", {"exit_code": True}, {"exit_code": "1"}, {"exit_code": 0}, {"nested": {"exit_code": 1}})):
            self.assertEqual(self.bash(str(i), output), "")
        for i in range(2):
            self.assertEqual(self.bash(f"ok{i}", {"exit_code": 1}), "")

    def test_scope_boundaries_and_stop_cleanup(self):
        self.prompt()
        for i in range(2):
            self.assertEqual(self.bash(str(i), {"exit_code": 1}), "")
        self.assertEqual(self.bash("other-turn", {"exit_code": 1}, turn_id="another"), "")
        self.assertEqual(self.bash("other-project", {"exit_code": 1}, cwd="/different"), "")
        self.assertEqual(self.bash("other-session", {"exit_code": 1}, session_id="unrelated"), "")
        self.assertEqual(self.call("Stop", {"stop_hook_active": True, "last_assistant_message": SECRET}), "")
        self.assertEqual(self.bash("t3", {"exit_code": 1}), "")

    def test_patch_advisory_is_not_proof_and_applies_once(self):
        self.prompt("Verify the final candidate")
        event = {"tool_name": "apply_patch", "tool_use_id": "p1", "tool_response": "Success"}
        msg = self.call("PostToolUse", event)
        self.assertIn("not proof", msg)
        self.assertEqual(self.call("PostToolUse", {**event, "tool_use_id": "p2"}), "")

    def test_bounded_state_retains_no_raw_values(self):
        for i in range(36):
            self.prompt("verify the final candidate " + SECRET, session_id=f"fixture-session-{i}")
        files = list(self.data.rglob("*"))
        state = next(f for f in files if f.is_file())
        raw = state.read_text()
        for value in (SECRET, CWD, SESSION, TURN, "fixture-session-", "do-not-open"):
            self.assertNotIn(value, raw)
        self.assertLess(len(json.loads(raw)), 33)
        self.assertLess(len(raw), 32768)

    def test_missing_data_symlink_and_malformed_payload_fail_open(self):
        self.assertIn("Architect", self.call("UserPromptSubmit", {"prompt": "Dr. Codex persona: Architect"}, root=False))
        alias = self.root / "alias"
        alias.symlink_to(self.data, target_is_directory=True)
        self.assertEqual(self.call("UserPromptSubmit", {"prompt": "Fix a typo"}, root=alias), "")
        self.assertFalse(list(self.data.iterdir()))
        self.assertEqual(self.call("PostToolUse", raw="not json"), "")
        self.assertEqual(self.call("Stop", raw=" "), "")
        self.assertEqual(self.call("UserPromptSubmit", raw="x" * 70000), "")
        self.assertEqual(self.call("UserPromptSubmit", {"hook_event_name": "Stop", "prompt": "Dr. Codex persona: Debugger"}), "")

    def test_symlink_state_is_neither_read_nor_written(self):
        self.prompt()
        file = next(f for f in self.data.rglob("*") if f.is_file())
        outside = self.root / "outside"
        outside.write_text(SECRET)
        file.unlink()
        file.symlink_to(outside)
        self.assertEqual(self.prompt(), "")
        self.assertEqual(outside.read_text(), SECRET)

    def test_invocations_preserve_role_and_readback(self):
        for i, text in enumerate((
            "Dr. Codex persona: Architect\r\nVerify the final candidate.",
            "$dr-codex-persona Architect — Validate this deliverable.",
            "$dr-codex\nDr. Codex persona: Architect\nCheck the release.",
            "Dr. Codex role: Architect\n$dr-codex:dr-codex-verification Check the result.",
        )):
            turn = f"verify-{i}"
            with self.subTest(prompt=text):
                self.assertIn("Architect", self.prompt(text, turn_id=turn))
                patch = {"tool_name": "apply_patch", "turn_id": turn, "tool_use_id": "p1"}
                self.assertIn("read back", self.call("PostToolUse", patch))
                self.assertEqual(self.call("PostToolUse", {**patch, "tool_use_id": "p2"}), "")

    def test_mention_is_not_a_role_selection(self):
        for prefix in ("$", "$dr-codex:"):
            with self.subTest(prefix=prefix):
                self.assertIn("Explorer", self.prompt(prefix + "dr-codex Plan a migration"))
                self.assertIn("Debugger", self.prompt(prefix + "dr-codex-persona Debug the failure."))
                self.assertIn("Curator", self.prompt(prefix + "dr-codex-persona Curator"))
                self.assertEqual(self.prompt(prefix + "dr-codex-persona-extra Plan a migration"), "")
                turn = prefix + "negative"
                self.prompt(prefix + "dr-codex-verification Do not verify the result.", turn_id=turn)
                self.assertEqual(self.call("PostToolUse", {"tool_name": "apply_patch", "turn_id": turn}), "")

    def test_literals_and_copyediting_stay_neutral(self):
        for text in ("Review the spelling of architecture", "Reviewer: architecture",
                     "Find the word 'skill' here", 'Why is the heading "Error" bold?',
                     "Plan B is a title.", "Debugging errors is a heading."):
            with self.subTest(prompt=text):
                self.assertEqual(self.prompt(text), "")
        self.assertIn("Debugger", self.prompt("Diagnose the 'checkout' regression."))
        self.assertIn("Architect", self.prompt("Review the `gateway` boundary."))

    def test_nested_state_does_not_silence_explicit_role(self):
        self.prompt()
        state = next(p for p in self.data.rglob("*") if p.is_file())
        state.write_bytes(b"[" * 16000 + b"]" * 16000)
        self.assertIn("Explorer", self.prompt("Dr. Codex persona: Explorer", turn_id="next"))

    def test_burst_keeps_latest_scope_even_with_timestamp_ties(self):
        import runpy
        from unittest.mock import patch

        handle = runpy.run_path(str(SCRIPT))["handle"]
        with patch("time.time", return_value=1800000000):
            for i in range(33):
                prompt = dict(session_id=str(i), turn_id=TURN, cwd=CWD,
                              hook_event_name="UserPromptSubmit", prompt="Verify the result")
                handle("UserPromptSubmit", prompt, str(self.data))
            event = dict(prompt, hook_event_name="PostToolUse", tool_name="apply_patch")
            self.assertEqual(handle("PostToolUse", dict(event, session_id="0"), str(self.data)), {})
            result = handle("PostToolUse", event, str(self.data))
            self.assertIn("read back", result["hookSpecificOutput"]["additionalContext"])

    def test_conversational_cues_and_neutral_controls(self):
        for prompt, expected in (
            ("Please give me a plan for the migration.", "Explorer"),
            ("Which service should own these records?", "Architect"),
            ("The build failed. Help me diagnose the cause.", "Debugger"),
            ("Can you recommend a tool for tracing calls?", "Curator"),
            ("Pick up from the last verified checkpoint.", "Trail Guide"),
            ("Why is 500 larger than 403?", ""),
            ("What is covered by this plan?", ""),
            ("How do you spell architecture?", ""),
            ("Who owns this bicycle?", ""),
            ("How do I change the ownership of my car?", ""),
            ("Review ownership of the new API.", "Architect"),
        ):
            with self.subTest(prompt=prompt):
                hint = self.prompt(prompt)
                if expected:
                    self.assertIn(expected, hint)
                else:
                    self.assertEqual(hint, "")

    def test_verification_after_edit_request(self):
        for i, (text, expected) in enumerate((
            ("Update the label and verify the saved result.", True),
            ("Update the version in foo.py and verify the result.", True),
            ("Dr. Codex persona: Explorer\nPlease fix this and verify the change.", True),
            ("Change the label but do not verify the result.", False),
            ('Edit the heading to "Check the result".', False),
        )):
            turn = f"compound-{i}"
            with self.subTest(prompt=text):
                self.prompt(text, turn_id=turn)
                out = self.call("PostToolUse", {"tool_name": "apply_patch", "turn_id": turn})
                self.assertEqual("read back" in out, expected)


if __name__ == "__main__":
    unittest.main()
