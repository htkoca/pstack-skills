# Runtime guidance

pstack supports T3 Code managing Codex, Claude Code, and Grok, plus each provider's native CLI. Skills describe logical work; the active session's tool schema determines the actual calls.

## Start each invocation

1. Determine the runtime from the session instructions and exposed tools, not the model's name. In T3 Code, read [T3 guidance](./t3-code.md) first. Use the provider guides only for capabilities actually exposed in this session: [Codex](./codex.md), [Claude Code](./claude-code.md), [Grok](./grok.md).
2. Derive `<pstack>` from this loaded skill's absolute path. It is the folder containing `skills/`, `common-agents/`, and `docs/`. Read bundled files locally.
3. Read [model policy](./models.md) and the target project's `.pstack/models.md` when present. Missing preferences mean inherit the current model and effort. Never infer provider IDs or construct model IDs from effort names.
4. Respect user and project instructions for scope, branches, worktrees, commits, reviews, communication, and installation. A skill does not override the host's permissions or authorize unrelated external actions.

Read host guides once per session; re-read model preferences when starting a task or after setup changes them. Keep the goal and verification requirements when translating tool calls.

## Portable operations

| Skill instruction | Required behavior |
| --- | --- |
| Delegate | Use the available native or T3 delegation route. Never call a provider-native tool absent from this session. |
| Use a named agent | Select the exposed registered role, or give a generic delegate the absolute shared agent-file path to read first. |
| Read-only review | Give a no-edit brief and use suitable exposed permissions. Prompt text alone is not a sandbox. Preserve needed shell/MCP access. |
| Run concurrently | Use disjoint files or isolated artifacts. Create worktrees only when allowed. Serialize shared writes when safe isolation is unavailable. |
| Ask the user | Use an exposed question tool or chat. Do not assume a particular tool name or option set. |
| Wait or monitor | Prefer the runtime's event/wait/PR-watch facilities. Follow its handback rules. Never invent a wake command or leave an unsupported background promise. |
| Drive the app | Use the project's real harness or an available browser, terminal, or app-control tool. Missing required evidence remains incomplete. |

## Paths

Resolve `<project-skills>` and `<user-skills>` from the provider guide. Inspect existing project conventions before creating a skill; plugin source stays in the plugin repository and installed caches are read-only. Creating or installing a new skill still requires the user's request.

`<workspace-transcripts>` means history explicitly scoped to the active project and session by the runtime. Use provided paths or history tools. Do not glob another provider's home directory or unrelated projects. If history is unavailable, say which evidence is missing and work from supplied context and the shared record; do not claim a transcript audit passed.

## Optional capabilities

External skills such as `deslop` and control integrations are optional. Use an available equivalent to perform the actual check, or report the missing check. Do not install dependencies automatically.

Cloud machines, persistent coordinators, webhook routines, and scheduled wakes require an explicitly available service. Local delegation does not imply those services exist. Use an authorized equivalent when it meets the same contract; otherwise identify the unsupported step and its effect on completion.
