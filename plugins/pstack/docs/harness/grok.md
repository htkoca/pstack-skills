# pstack in Grok

In T3 Code, follow [T3 guidance](./t3-code.md) first. The mappings below describe the native Grok CLI and apply only to exposed tools.

## Skills and agents

Grok accepts this package's Claude-compatible manifest and discovers shared skills and Markdown agents. Plugin agents are namespaced, including `pstack:poteto-agent` and `pstack:comment-sicko`; compatibility imports from other providers are not required.

Native delegation uses `spawn_subagent`. Use a namespaced `subagent_type` only when that value is in its current enum. Omit it for the default generic agent; built-in role names are not necessarily legal enum values. Give a generic delegate the shared agent-file and `worker.md` paths to read first.

Collect background results with `get_command_or_subagent_output` when exposed. Use only supported spawn arguments, such as `prompt`, `description`, `run_in_background`, `isolation`, `cwd`, and `resume_from`; the live schema governs which are accepted. A `cwd` override and worktree isolation cannot be combined. Do not use worktree isolation when the operator forbids it.

Capability mode and persona selection are not arbitrary spawn arguments. A read-only review brief does not itself change tools. Preserve shell/MCP access needed for evidence and use actual host restrictions when available.

## Models and paths

Follow [model policy](./models.md). By default agents inherit the parent model. Grok may hide the spawn-time model field under its model-inheritance setting; omit it in that case. Do not alter that setting, roles, or personas to bypass the operator's configuration. An explicit model needs a real catalog entry and a supported spawn or T3 route. Never replace Grok choices with another vendor's defaults.

- `<project-skills>`: `.grok/skills/`.
- `<user-skills>`: `${GROK_HOME:-~/.grok}/skills/`.
- Model preferences: project `.pstack/models.md`, read by pstack; do not change native `config.toml` during setup.
- History: current-project history exposed by Grok or T3. Do not assume an upstream editor's transcript directories exist.

Webhook routines and scheduled jobs still require an available automation service. A CLI session is not a persistent webhook bot by itself.

## References

- [Subagents and model inheritance](https://github.com/xai-org/grok-build/blob/main/crates/codegen/xai-grok-pager/docs/user-guide/16-subagents.md)
- [Plugins and bundled agents](https://github.com/xai-org/grok-build/blob/main/crates/codegen/xai-grok-pager/docs/user-guide/09-plugins.md)
