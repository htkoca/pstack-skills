### Opening a PR

Use the active runtime's forge and monitoring tools first. In T3 Code, follow the T3 guide for PR linking, checks, watches, and handback. CLI commands below are native-session examples, not instructions to bypass T3's tools. Commits, pushes, merges, and external comments still require the operator's authorization.

Invoked at the end of every other playbook.

Follow the operator's branch and isolation policy, keeping unrelated work out of the change. Make commits and open a PR only when authorized. Before a commit, review the diff for code slop with an available cleanup skill or direct inspection; report what actually ran.

Title: `type(scope): subject`, naming a real symbol when one carries the change. Body: a one-minute briefing under 40 lines with these `##` headings in order, dropping empty ones: `## Why`, `## What changed`, `## Scope`, `## Tradeoffs` (only rejected alternatives a reviewer would otherwise ask about), `## Blast Radius`, `## Verification`.

Stack follow-ups by base branch. Open PRs ready, through the run's PR tool with `draft: false`. Without one, use `gh pr create` without `--draft`, or `origin pr create --status open` when Origin's CLI resolves the repository. Opening a PR does not start a babysit.
