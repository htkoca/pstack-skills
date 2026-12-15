# pstack in T3 Code

T3 Code manages provider sessions. The active thread may run Codex, Claude Code, or Grok while exposing T3 orchestration tools, native tools, or both. Use the actual session's instructions and schemas; installing a provider plugin does not guarantee T3 imports its named-agent registry.

## Task ownership and delegation

The current chat owns the playbook, scope, and proof. Ordinary work needs no new T3 thread. For a pstack step that requires delegation:

1. Use the provider's native child-agent tool when it supports the requested model and settings within the current session's limits.
2. Use `delegate_task` for another provider, an explicit separate-checkout request, or requested settings that need it. Read `orchestrator_capabilities` once before the first delegation, then again only when the runtime's rules require it. Check `canRunChildTask`, constraints, actual model IDs, and option records. Put requested provider options in `target.options`.
3. If the requested provider or model is unavailable, report it. Do not switch providers, launch a CLI child, or invent a fallback to evade that limit. An ordinary task may continue on the current model only when it still meets the user's requirements, with the missing lane identified.

A pstack agent is a prompt role. If the current native schema cannot select its name, begin the child's brief with the absolute `worker.md` path and include the absolute shared agent-file path and task scope. Do not pass a fabricated agent-type field to T3.

Keep the current checkout and branch when the user requests that. Separate checkouts use the supported isolation field only when authorized; do not create shell worktrees to simulate T3-managed isolation. New top-level threads are only for an explicit request for a new thread, not a request for subagents.

## Results, waits, and external actions

Follow a delegate's returned `next` instructions. Do not poll or sleep around a running T3 delegate. Use the runtime's prescribed wait/handback behavior and cancel work that has been replaced. A new independent review is a fresh delegate task; inspect findings yourself before fixing them.

Use T3's PR and check tools when required by this runtime. Link PRs after creation or pushes, and use its PR-watch mechanism when work is waiting on checks or reviews; never replace it with a CLI watch loop. Use the active secret-request tool when a credential is needed. Browser tasks follow T3's preview/browser rules. A skill never authorizes messaging other people or publishing changes beyond the user's request.

## Models, skills, and history

Read [model policy](./models.md) and project `.pstack/models.md`. Preserve the thread's provider, model, options, and permissions unless the user chooses a supported alternative. Do not assume a provider labelled Grok has a particular provider-instance ID; use the catalog's exact ID and capability record.

Use the skills the current provider session actually exposes, or explicitly read this checkout's `plugins/pstack-skills/skills/<name>/SKILL.md`. For newly authored project skills, use that provider's project skill root and report if native discovery in T3 remains unverified. Do not install copies into each provider just to make a delegated prompt readable.

Use T3's thread-read tools for a named T3 thread, and use its returned link when referring to it. A thread ID is not a local transcript filename. Do not scan every provider's chat storage to locate a T3 conversation. For local source evidence, use the exact paths supplied by the runtime.

Capability checks are observations of this session, not permanent declarations of support. A provider can be usable for a main thread while unavailable for child tasks. Report that distinction when it affects a workflow.
