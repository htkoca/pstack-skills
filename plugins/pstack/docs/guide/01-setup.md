# Set up pstack

Use the same shared skills in T3 Code chats running Codex, Claude Code, or Grok. Start with a small task whose success you can check.

## Install the plugin

See the [installation instructions](../../README.md). In T3 Code, read the [T3 runtime guide](../harness/t3-code.md) before using provider-native commands. An existing local checkout can also be read directly; installing a plugin is not required merely to follow its instructions.

Each chat detects its own available tools. A Codex chat's delegation capabilities do not determine what a later Claude Code or Grok chat can do. Native named agents and provider plugin discovery may differ from the tools T3 exposes.

## Pick your models

The default is to inherit the current chat's model and reasoning setting for every role. To choose alternatives, invoke [setup-pstack](../../skills/setup-pstack/SKILL.md). It checks the current runtime's catalog and writes project-local `.pstack/models.md` after confirming your choices.

The file preserves exact provider/model choices; it does not replace Grok choices with another vendor's defaults. Budget labels apply only supported reasoning options and never change a model ID. A same-model panel is reported as same-model review. Requested comparisons across particular models still require those models to be available.

Pstack reads this preference file on the next invocation, without a restart. It does not change provider configuration. Installing or changing native agent definitions may require a fresh provider session.

## Accept the verification offers, or don't

Setup can offer a project-local [verification skill](../../skills/create-verification-skill/SKILL.md) or [formal verification skill](../../skills/create-formal-verification-skill/SKILL.md). It creates neither unless you ask. The output goes into the active provider's project skill directory, resolved by the [runtime guide](../harness/README.md).

An existing app harness can supply the same proof. Missing runtime access is reported as incomplete evidence, not a passing check.

## Keep the cost in check

Use fewer workers, smaller supported budgets, or the inherited session model. Reserve large panels for a question where separate attempts or review can change the result. You do not need several model vendors for a normal task.

## Run your first task

Point the chat at poteto-mode using its installed skill or local path, then state a goal and a check:

```text
Use poteto-mode to add a --json flag. Keep text output byte-identical.
Verify both modes and stop before committing.
```

The main chat owns the playbook. It delegates only through tools this session exposes and carries the user's scope, branch, worktree, and commit preferences into each brief. Invoke the skill again for a new task; persistent-mode shortcuts are host-specific.

Next: [Route work through poteto-mode](./02-poteto-mode.md).
