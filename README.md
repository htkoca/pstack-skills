# pstack

One shared set of skills supports T3 Code with Codex, Claude Code, and Grok, plus their native CLIs and Hermes Agent.

This fork is maintained by [Tony Ko](https://github.com/htkoca). Lauren Tan created the [original pstack for Cursor](https://github.com/cursor/plugins/tree/main/pstack).

## Use in T3 Code

Invoke the installed poteto-mode skill or point the active chat at `plugins/pstack/skills/poteto-mode/SKILL.md` in this checkout. The chat keeps its current provider. Each new chat detects its own available tools and uses the [T3 runtime guide](./plugins/pstack/docs/harness/t3-code.md).

Skills inherit the current model and reasoning by default. Optional project preferences live in `.pstack/models.md`; [setup-pstack](./plugins/pstack/skills/setup-pstack/SKILL.md) configures them without changing provider settings.

The [plugin README](./plugins/pstack/README.md) lists every skill and both agents. The [runtime guides](./plugins/pstack/docs/harness/README.md) explain delegation, model choices, paths, and capability limits.

See [AGENTS.md](./AGENTS.md) for repository maintenance and validation rules.

## Distribution

The Codex, Claude Code, and Grok CLIs use the `htkoca-pstack` marketplace:

```sh
claude plugin marketplace add https://github.com/htkoca/pstack-skills.git
claude plugin install pstack@htkoca-pstack
```

```sh
codex plugin marketplace add https://github.com/htkoca/pstack-skills --ref main
codex plugin add pstack@htkoca-pstack
```

```sh
grok plugin marketplace add https://github.com/htkoca/pstack-skills.git
grok plugin install 'https://github.com/htkoca/pstack-skills.git#plugins/pstack' --trust
```

These commands require the published layout and Git access. Local checkout paths also work. Native Claude Code and Grok load bundled agents. Native Codex needs the [TOML templates](./plugins/pstack/codex-agents/) installed separately; T3 can pass the shared agent prompt when its tools cannot select a named role. See [agent support](./plugins/pstack/docs/harness/codex.md).

### Hermes Agent

Install from Git. These steps were tested with Hermes Agent 1.0.3.

```sh
hermes plugins install htkoca/pstack-skills/plugins/pstack --no-enable
hermes plugins enable pstack
```

Start a new session and ask Hermes to load `pstack:poteto-help`. Hermes can delegate with the bundled agent prompts. See the [Hermes runtime guide](./plugins/pstack/docs/harness/hermes.md).

A Marketplace listing requires a separate [Hermes catalog review](https://github.com/NousResearch/hermes-agent/tree/main/plugin-catalog) of a published commit. Use `plugins/pstack` as the catalog subdirectory.

## Packaging

Use Python 3.11 or newer to run the package checks.

```sh
python3 scripts/sync_plugin.py --check
python3 scripts/check_compatibility.py
python3 -m unittest discover -s scripts -p 'test_*.py'
python3 scripts/package_plugins.py --check
hermes plugins validate plugins/pstack
python3 scripts/package_plugins.py
```

After editing skill descriptions or agent prompts, run `python3 scripts/sync_plugin.py`. ZIPs go to ignored `dist/`. Validation and packaging never install anything or change provider settings. CLI validators check discovery, not end-to-end execution of every workflow.

## License

[MIT](./LICENSE). Copyright 2026 Lauren Tan.
