# pstack in Codex

In T3 Code, follow [T3 guidance](./t3-code.md) first. Native Codex configuration does not add tool parameters to a T3 session.

## Skills and agents

Codex plugins load shared skills but do not register `agents/*.md`. Native custom agents use project `.codex/agents/*.toml` or `${CODEX_HOME:-~/.codex}/agents/*.toml`. Generated definitions are included in [`codex-agents/`](../../codex-agents/); they contain `name`, `description`, and `developer_instructions` and inherit the session model and permissions.

When explicitly installing native named agents, copy those templates into the intended agent directory while preserving custom definitions, then start a new native session. The ops Codex installer performs this copy. Template copies need refreshing when their shared prompts change; package generation does not install them.

In T3 or when the native spawn schema cannot select that role, give a generic delegate the absolute `agents/poteto-agent.md` or `agents/comment-sicko.md` path to read first. Include the package root, `worker.md`, and full `poteto-mode` path. This uses the prompt without claiming a named agent was registered.

## Native tools and paths

Use the current native spawn, message, and wait tools. Their names and accepted options come from the session, not the skill. Do not pass foreign agent-type, background, cloud, or read-only arguments. Read-only scope is an instruction unless the tool exposes a permission boundary. If no subagent tool exists, perform the core task directly and report the missing independent-review lane.

- `<project-skills>`: `.agents/skills/`.
- `<user-skills>`: `~/.agents/skills/` unless the runtime specifies another root.
- Model preferences: project `.pstack/models.md`; follow [model policy](./models.md).
- History: the current project's runtime-provided history tools or paths. Missing history is a reported limit, not permission to scan other projects.

## References

- [Custom agents](https://learn.chatgpt.com/docs/agent-configuration/subagents#custom-agents)
- [Plugin packages](https://developers.openai.com/plugins/build/plugins)
- [Plugin manifest fields](https://github.com/openai/codex/blob/main/codex-rs/plugin/src/manifest.rs)
