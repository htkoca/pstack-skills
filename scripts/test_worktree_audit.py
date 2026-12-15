#!/usr/bin/env python3
"""Check scoped-history behavior without creating worktrees or reading real chats."""

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "plugins/pstack-skills/skills/poteto-mode/scripts/worktree-audit.sh"


class WorktreeAuditTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="pstack-audit-test-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.main = self.root / "repo with spaces"
        self.child = self.root / "worktree [one] with spaces"
        self.history = self.root / "history"
        binaries = self.root / "bin"
        for directory in [self.main, self.child, self.history, binaries]:
            directory.mkdir()
        for tool in ["rg", "jq"]:
            target = shutil.which(tool)
            if target is None:
                self.skipTest(f"{tool} is required by the audit script")
            (binaries / tool).symlink_to(target)
        fake_git = binaries / "git"
        fake_git.write_text(f"#!{sys.executable}\n" + '''import os, sys
args = sys.argv[1:]
if args[:1] == ['-C']:
    args = args[2:]
command = args[0]
if command == 'worktree':
    print('worktree ' + os.environ['PSTACK_AUDIT_MAIN'] + '\\n')
    print('worktree ' + os.environ['PSTACK_AUDIT_CHILD'] + '\\n')
elif command == 'rev-parse':
    print('.git' if '--git-dir' in args else 'a' * 40)
elif command == 'log':
    print(os.environ['PSTACK_AUDIT_TIME'])
elif command == 'status':
    print(os.environ.get('PSTACK_AUDIT_DIRTY', ''), end='')
elif command == 'symbolic-ref':
    print('topic')
elif command == 'merge-base':
    pass
elif command == 'show-ref':
    sys.exit(1)
else:
    raise SystemExit('Unexpected mocked git call: ' + repr(args))
''')
        fake_git.chmod(0o755)
        fake_gh = binaries / "gh"
        fake_gh.write_text("#!/bin/sh\nprintf '[]\\n'\n")
        fake_gh.chmod(0o755)
        self.environment = {
            **os.environ,
            "PATH": f"{binaries}:/usr/bin:/bin",
            "PSTACK_AUDIT_MAIN": str(self.main),
            "PSTACK_AUDIT_CHILD": str(self.child),
            "PSTACK_AUDIT_TIME": str(int(time.time())),
        }

    def audit(self, *arguments):
        return subprocess.run(
            ["/bin/bash", str(SCRIPT), "-b", "main", *arguments, str(self.main)],
            cwd=self.root, env=self.environment, capture_output=True, text=True,
        )

    def test_missing_history_requires_verification(self):
        result = self.audit()
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertIn("\tverify-no-history\t" + str(self.child), result.stdout)

    def test_explicit_relative_history_handles_spaces_and_literal_paths(self):
        (self.history / "session with spaces.jsonl").write_text(str(self.child) + "/file.ts\n")
        result = self.audit("--transcripts", "history")
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertIn("\tverify-recent-chat\t" + str(self.child), result.stdout)

    def test_unavailable_history_fails_before_scanning(self):
        result = self.audit("--transcripts", "missing-history")
        self.assertEqual(2, result.returncode)
        self.assertIn("transcript directory not found", result.stderr)

    def test_dirty_work_stays_on_hold(self):
        self.environment["PSTACK_AUDIT_DIRTY"] = " M file.ts\n"
        result = self.audit()
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertIn("\thold-wip\t" + str(self.child), result.stdout)


if __name__ == "__main__":
    unittest.main()
