"""Regression: constructed plugin commands must keep driver command_start prefix."""
from __future__ import annotations

import unittest


def apply_command_prefix(command: str, prefix: str, *, to_me_at: bool = False) -> str:
    """Mirror the prefix normalization used before reinjecting the synthetic event."""
    func1_args = command
    if func1_args and func1_args.startswith("@"):
        func1_args = func1_args[1:].lstrip()
        to_me_at = True
    if prefix and func1_args and not func1_args.startswith(prefix):
        func1_args = f"{prefix}{func1_args}"
    return func1_args


class CommandPrefixTests(unittest.TestCase):
    def test_adds_prefix_when_missing(self) -> None:
        self.assertEqual(apply_command_prefix("status", "/"), "/status")
        self.assertEqual(apply_command_prefix("雀魂信息 无铭金重", "/"), "/雀魂信息 无铭金重")

    def test_keeps_existing_prefix(self) -> None:
        self.assertEqual(apply_command_prefix("/status", "/"), "/status")

    def test_empty_prefix_unchanged(self) -> None:
        self.assertEqual(apply_command_prefix("status", ""), "status")

    def test_strips_at_then_adds_prefix(self) -> None:
        self.assertEqual(apply_command_prefix("@status", "/"), "/status")


class SourceGuardTests(unittest.TestCase):
    def test_source_contains_prefix_guard(self) -> None:
        from pathlib import Path

        source = Path("nonebot_plugin_llm_plugins_call/__init__.py").read_text(
            encoding="utf-8"
        )
        self.assertIn("not func1_args.startswith(prefix)", source)
        self.assertIn('func1_args = f"{prefix}{func1_args}"', source)


if __name__ == "__main__":
    unittest.main()
