# pstack in Claude Code

In T3 Code, follow [T3 guidance](./t3-code.md) for orchestration. The mappings below describe native Claude Code and apply only when those tools are exposed.

## Skills and agents

The plugin exposes skills such as `/pstack-skills:poteto-mode` and the agents `pstack-skills:poteto-agent` and `pstack-skills:comment-sicko`. The main chat owns the playbook. A delegate receives the absolute package root, `worker.md`, the selected agent file, task scope, and verification contract.

Use `Agent` for native delegation and only its accepted fields. Select the namespaced agent when present. Otherwise use an available generic agent with the shared prompt files in its brief. Task-list and question tools depend on the current session; use those exposed or a short in-chat checklist/question. Background and isolation options are optional and must respect the user's worktree preference.

## Models and paths

Follow the shared [model policy](./models.md). Agent definitions do not pin a model. Inherit unless the user selects a model alias or ID and effort accepted by the current tool. Do not infer cross-provider access from Claude Code's model list.

- `<project-skills>`: `.claude/skills/`.
- `<user-skills>`: `${CLAUDE_CONFIG_DIR:-~/.claude}/skills/`.
- Model preferences: project `.pstack/models.md`, read by pstack; do not write global rules during setup.
- History: only this project's runtime-provided session history. Prefer a supplied path/tool; do not guess another project's transcript slug.

Read another bundled skill by its absolute file path if the native skill tool cannot invoke it. A prompt-level read-only brief does not remove shell or MCP capabilities; use actual tool restrictions when available.

## References

- [Custom subagents](https://code.claude.com/docs/en/sub-agents)
- [Plugin manifest](https://code.claude.com/docs/en/plugins/manifest-reference)
