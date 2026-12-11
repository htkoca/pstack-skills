# Agent Instructions

See [README.md](README.md) for distribution and [runtime guidance](plugins/pstack/docs/harness/README.md) for how the shared skills run.

## Version the plugin

Keep the identity, shared metadata, and version consistent in:

- `plugins/pstack/plugin.json`
- `plugins/pstack/.claude-plugin/plugin.json`
- `plugins/pstack/.codex-plugin/plugin.json`
- `plugins/pstack/.cursor-plugin/plugin.json`

On each commit that changes the plugin, bump its patch version without being
asked. A version already bumped for the pending change does not need another
bump. Root-only documentation and catalog edits do not require a plugin bump.
Minor and major versions are the owner's choice.

Preserve Lauren Tan's attribution and MIT license. Keep the fork's repository
and homepage URLs accurate. Installs are snapshots; pushing source does not
update an installed copy automatically.

## Keep one portable source

Shared skills live at `plugins/pstack/skills/`. Do not maintain separate skill
copies for Codex, Claude Code, or Grok. Keep provider-specific tool names,
arguments, paths, and capabilities in `docs/harness/`; shared skills link to
that guidance and describe the work without assuming a provider API.

T3 Code manages the provider chats. Detect the active session's tools and
capabilities each time; a Codex chat does not determine what a later Claude
Code or Grok chat exposes. Read the T3 guide before native provider mappings.
Do not switch providers, invent model IDs, or bypass unavailable delegation.

Models and reasoning inherit the current session by default. Optional role
preferences belong in the target project's `.pstack/models.md`; setup must
not change native provider settings or replace another vendor's choices.
User scope, branch, worktree, commit, review, and communication rules prevail.
Installation does not connect services or grant extra permissions.

## Keep agents shared

`plugins/pstack/common-agents/*.md` owns each agent's prompt. Claude Code and
Cursor read these files through their manifests. Grok reads generated Markdown
copies in `agents/`, and Codex uses generated TOML templates in `codex-agents/`.
T3 may need the shared prompt in a generic delegate's brief. Claim registration
only when the host exposes the named agent.

Run `python3 scripts/sync_plugin.py` after changing agent prompts or skill
descriptions. Never hand-edit generated Codex templates or the plugin README.
Carry the absolute worker and agent-file paths in delegated briefs.

## Keep documentation and distribution consistent

The generated [plugin README](plugins/pstack/README.md) lists every skill with
its full frontmatter description and a working link. The root README links
to that catalog and owns installation and packaging instructions.

Keep both root marketplace catalogs listing the same plugin and contained
relative source path. Grok accepts the Claude-compatible catalog. Keep
`extensions.com.openai.interface` equal to the Codex manifest's `interface`;
the inline extension replaces the compatibility overlay rather than merging.

Preserve repository visibility and account sharing. Publish, push, install,
or update account plugins only within the user's authorization. Follow the
requested checkout and branch; do not create worktrees when forbidden.
Keep local caches, generated ZIPs, secrets, and machine configuration out of git.

## Verify changes

Run the source checks:

```sh
python3 scripts/sync_plugin.py --check
python3 scripts/check_compatibility.py
python3 -m unittest discover -s scripts -p 'test_*.py'
python3 scripts/package_plugins.py --check
```

When available, run `claude plugin validate . --strict`,
`claude plugin validate plugins/pstack --strict`, and
`grok plugin validate plugins/pstack`. Rebuild with
`python3 scripts/package_plugins.py` and verify the final ZIP's contents.

These checks prove packaging, instruction consistency, and discovery, not
end-to-end model behavior. Report missing tools, unavailable providers,
unexecuted workflow checks, and installation verification separately.
