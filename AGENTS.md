# Agent Instructions

## Start

- Read [README.md](README.md) for distribution and [runtime guidance](plugins/pstack-skills/docs/harness/README.md) for host behavior.
- Load the user's git and writing skills before implementing changes. Read the active host guide before changing a workflow that calls host tools.

## Versioning

Keep the identity, shared metadata, and version consistent in:

- `plugins/pstack-skills/plugin.json`
- `plugins/pstack-skills/.claude-plugin/plugin.json`
- `plugins/pstack-skills/.codex-plugin/plugin.json`
- `plugins/pstack-skills/.cursor-plugin/plugin.json`

On each commit that changes the plugin, bump its patch version without being
asked. A version already bumped for the pending change does not need another
bump. Root-only documentation and catalog edits do not require a plugin bump.
Minor and major versions are the owner's choice.

Preserve Lauren Tan's attribution and MIT license. Keep the fork's repository
and homepage URLs accurate. Installs are snapshots; pushing source does not
update an installed copy automatically.

## Keep one portable source

Shared skills live at `plugins/pstack-skills/skills/`. Use the same source across hosts.
Keep host-specific tool names, arguments, paths, and capabilities in
`docs/harness/`. Shared skills link to that guidance.

T3 Code manages the provider chats. Detect the active session's tools and
capabilities each time; a Codex chat does not determine what a later Claude
Code or Grok chat exposes. Read the T3 guide before native provider mappings.
Do not switch providers, invent model IDs, or bypass unavailable delegation.

Roles use the host's delegation defaults. Optional role preferences belong in
the target project's `.pstack/models.md`. Setup must preserve native provider
settings and preferences for other hosts.
User scope, branch, worktree, commit, review, and communication rules prevail.
Installation does not connect services or grant extra permissions.

## Keep agents shared

`plugins/pstack-skills/common-agents/*.md` owns each agent's prompt. Claude Code and
Cursor read these files through their manifests. Grok reads generated Markdown
copies in `agents/`, and Codex uses generated TOML templates in `codex-agents/`.
Hermes and T3 can pass the shared prompt in a generic delegate's brief. Claim
registration only when the host exposes the named agent.

Run `python3 scripts/sync_plugin.py` after changing agent prompts or skill
descriptions. Never hand-edit generated Codex templates or the plugin README.
Carry the absolute worker and agent-file paths in delegated briefs.

## Keep documentation and distribution consistent

The generated [plugin README](plugins/pstack-skills/README.md) lists every skill with
its full frontmatter description and a working link. The root README links
to that catalog and owns installation and packaging instructions.

Keep both root marketplace catalogs listing the same plugin and contained
relative source path. Grok accepts the Claude-compatible catalog. Keep
`extensions.com.openai.interface` equal to the Codex manifest's `interface`;
the inline extension replaces the compatibility overlay rather than merging.

Hermes reads `plugins/pstack-skills/plugin.json` and the immediate skill directories.
Marketplace submissions use a published full commit SHA and the
`plugins/pstack-skills` subdirectory in the upstream Hermes catalog.

## Verify changes

Run the source checks with Python 3.11 or newer:

```sh
python3 scripts/sync_plugin.py --check
python3 scripts/check_compatibility.py
python3 -m unittest discover -s scripts -p 'test_*.py'
python3 scripts/package_plugins.py --check
hermes plugins validate plugins/pstack-skills
```

When available, run `claude plugin validate . --strict`,
`claude plugin validate plugins/pstack-skills --strict`, and
`grok plugin validate plugins/pstack-skills`. Rebuild with
`python3 scripts/package_plugins.py` and verify the final ZIP's contents.

Report missing tooling, untested workflows, and installation results. Claim
model behavior only after testing the workflow in that host.

## Changes

- Preserve repository visibility and account sharing. Get the owner's authorization before committing, pushing, publishing, or changing installed account plugins.
- Follow the requested checkout and branch. Keep caches, generated ZIPs, secrets, and machine configuration out of Git.
