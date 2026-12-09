---
name: setup-pstack
description: "Configure pstack model and reasoning preferences per role for T3 Code, Codex, Claude Code, or Grok. Detects current-host capabilities and writes project-local .pstack/models.md. Use for /setup-pstack, \"configure pstack models\", \"pstack budget\", or changing model choices."
---

Read [runtime guidance](../../docs/harness/README.md) before following this skill.

# Setup pstack

Configure role preferences for the current project in `.pstack/models.md`. The same file works in T3 Code, Codex, Claude Code, and Grok. It is read by pstack, not an automatically loaded host rule.

## 1. Detect capabilities

Read the current host guide and [model policy](../../docs/harness/models.md). Use the actual delegation schema and available model catalog. Do not infer a model's availability from its vendor or synthesize IDs from reasoning labels. If model selection is hidden or no catalog is available, `inherit-parent` still works; explain that explicit overrides cannot be verified.

## 2. Load existing choices

Read `.pstack/models.md` in the target project's root if it exists. Preserve explicit choices across vendors. Do not classify a model as obsolete from its prefix or silently replace it with another vendor. Do not read or migrate another host's global configuration unless the user requests that migration.

## 3. Choose a budget and roles

Show the current choices and ask which to keep or change using the host's available question tool, or plain chat. Offer `inherit` (default), `small`, `medium`, and `large` as relative budgets. `inherit` preserves the session's reasoning setting. Other budgets select only supported effort values for each chosen model; if the host cannot set effort independently, record the preference and explain that it cannot be applied. Never encode effort by inventing a model ID.

The default for every role is the session model. Default panels have two fresh agents on that model. When the user chooses available alternatives, list each actual model and reasoning setting before saving. A user-requested multi-vendor review needs models from those vendors; a same-model panel does not satisfy that request.

## 4. Write the project preferences

Invoking this setup skill authorizes this project preference file, not edits to native host configuration or plugin installation. Use this shape, replacing values only with the user's confirmed choices:

```text
# pstack models
format: 1
budget: inherit
reasoning: inherit-parent
feature, refactoring: inherit-parent
bug-fix: inherit-parent
perf-issue: inherit-parent
hillclimb: inherit-parent
judgment and prose: inherit-parent
arena runners: inherit-parent, inherit-parent
arena cross-judge pool: inherit-parent
swarm workers: inherit-parent
interrogate reviewers: inherit-parent, inherit-parent
```

`auto` is accepted as a legacy alias for `inherit-parent`; omit native model and effort overrides for either. Repeated panel entries are separate agents, not duplicate rows to remove. A missing role inherits the session. Store only pstack preferences and replace this file only; preserve other files in `.pstack/`.

## 5. Validate and report

Check that every explicit model is available to the current host and that any requested effort is supported. If a saved choice belongs to another host and is unavailable here, retain it and report it; ask for a current-host choice or inheritance before claiming setup is ready. Do not rewrite the saved model to another vendor.

Read the file back. State the path, budget, panel sizes, and any unapplied preference. Skills re-read it on their next invocation; no restart is needed for this preference file. Native agent-definition changes may require a new session.

## 6. Offer verification setup

If the project has no way to drive and verify the real app, offer `create-verification-skill` once. If it has concurrency, state machines, or another property suited to formal verification and no such skill, offer `create-formal-verification-skill` once. Generate or install neither without the user's request.
