# pstack in Hermes Agent

## Skills and agents

Find pstack skills with `skills_list` and load their qualified names with `skill_view`, for example `pstack-skills:poteto-mode`. Use the returned `skill_dir` to find the package root two directories up. Read bundled guides and scripts through their absolute paths with the filesystem tools.

Hermes loads the portable skills. For either bundled agent, use `delegate_task` with a `goal` and `context`. Put the absolute path to [poteto-agent](../../common-agents/poteto-agent.md) or [comment-sicko](../../common-agents/comment-sicko.md) in `context` and tell the child to read it first. For a poteto worker brief, also include the absolute path to [worker.md](../../skills/poteto-mode/worker.md). Include the workspace path, assigned files, expected output, and verification steps. These prompts run through generic Hermes delegates.

Use the `tasks` array for independent children when the current schema exposes it. Let Hermes deliver the results for the current session. A fresh child needs its own brief, including goals and earlier decisions. For parallel edits, confirm that the children have disjoint files or verified isolation. Check the selected backend and workspace before relying on isolation. Ask for no edits in a review brief and use actual tool restrictions when available.

## Models and paths

Follow the [model policy](./models.md). Hermes normally inherits the parent model. Its existing delegation settings or active backend may supply a different model. The default strategy has no per-task model field. Apply saved role preferences only through options in the live delegation schema and keep the active Hermes configuration intact.

- `<project-skills>` lives at `.hermes/skills/` or `.agents/skills/` in the trusted project.
- `<user-skills>` lives at `${HERMES_HOME:-~/.hermes}/skills/` for the active profile.
- Use workspace and history paths supplied by Hermes for the active project and session.

Workflows can invoke shell commands and use the tools and project files available to the current session. GitHub, browser, and scheduled workflows require the corresponding configured tools and authorization.

[Hermes skills guide](https://hermesagent.com/docs/user-guide/features/skills) · [Hermes delegation reference](https://hermesagent.com/docs/user-guide/features/delegation)
