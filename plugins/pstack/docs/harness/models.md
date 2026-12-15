# Model policy

All pstack roles leave model and reasoning overrides unset by default. The active runtime applies its delegation defaults, including any existing Hermes delegation configuration. Apply pstack role preferences only when the current runtime exposes a matching option.

## Preferences

`setup-pstack` writes `.pstack/models.md` in the target project. It is a pstack preference file, not native host configuration. Read it before choosing workers or reviewers. A missing file, role, or `inherit-parent`/`auto` value means omit model and effort overrides. Do not substitute a generic agent for a named role solely to inherit the model; preserve the agent instructions.

For explicit choices, record the exact model ID, provider instance when using T3, and supported option names/values alongside each role. Lists preserve their order and repeated entries. The `arena runners` and `interrogate reviewers` defaults are two separate inherited-model agents. `arena cross-judge pool` defaults to one fresh inherited-model reviewer. Other roles default to one inherited-model worker.

## Validate against the runtime

- In T3, obtain provider/model/option records from `orchestrator_capabilities`. A provider's name does not imply that it can run a child task. Respect its capability flag and constraints. Persist IDs returned by that catalog, not labels guessed from the CLI name.
- In native sessions, use the exposed delegation schema and model catalog. If model selection is hidden, inherit. Do not write agent configs, personas, or global settings to bypass that limit.
- Reasoning is a separate supported option, not a model-name suffix. Budget labels are relative preferences; apply only values supported by the selected model and tool. Omit unsupported overrides and report them.
- Do not replace a saved model because it belongs to another vendor or resembles an old default. A model unavailable in this host is an unapplied preference, not permission to rewrite it.

## Failed or unavailable choices

Do not repeat a rejected ID or guess a replacement. Report the missing choice. If an explicit model or vendor is part of the user's acceptance criteria, leave that lane incomplete until an available choice is provided. Otherwise, a fresh inherited-model agent may perform the task with the limitation disclosed. Never label same-model review as multi-model or multi-vendor review.

Independent review means a fresh context with its own evidence. Another vendor can add diversity when available, but basic pstack workflows do not require access to several vendors. A user-requested comparison across specific models still requires those models.
