#!/usr/bin/env python3
"""Regression checks for assumptions that previously broke other providers."""

import unittest

from check_compatibility import instruction_issues


class InstructionCompatibilityTests(unittest.TestCase):
    def test_rejects_old_model_migration(self):
        text = "Replace old grok-4 entries with claude-opus-5-5-high-fast."
        self.assertIn((1, "hard-coded model ID"), instruction_issues(text))

    def test_rejects_foreign_tools_and_arguments(self):
        self.assertTrue(instruction_issues('Spawn Task with subagent_type: generalPurpose.'))
        self.assertTrue(instruction_issues('run_in_background: true'))
        self.assertTrue(instruction_issues('readonly: true'))

    def test_rejects_editor_history_and_automation(self):
        self.assertTrue(instruction_issues('Read ~/.cursor/projects/*/agent-transcripts.'))
        self.assertTrue(instruction_issues('Call update_state and SendToUser.'))
        self.assertTrue(instruction_issues('Use /loop until done.'))

    def test_accepts_inherited_models_and_scoped_runtime_operations(self):
        text = """Read .pstack/models.md; default to inherit-parent.
Resolve the exact provider, model, and options from the runtime catalog.
Use a registered agent or provide the shared agent prompt in the brief.
Read only the supplied workspace transcript scope.
type Id = string & { readonly __brand: 'Id' };
"""
        self.assertEqual([], instruction_issues(text))


if __name__ == "__main__":
    unittest.main()
