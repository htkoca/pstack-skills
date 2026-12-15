### Authoring or modifying a skill

**You own the skill's voice.**

1. Use the current host's available skill-authoring guidance. If none is exposed, write a SKILL.md with valid name/description frontmatter, a scoped trigger, and linked supporting files in the host's project skill directory. Do not install an authoring dependency.
2. Validate the skill: frontmatter has `name` and `description`, referenced files exist, cross-skill links resolve.
3. Test cases if structural. Skip if subjective.
4. Run **Opening a PR**.

When in doubt, delete. Keep only prose that changes a decision. Tell it to do the thing and skip the reason. Explain only when the rule is confusing without one. Match tone to scope. Point at structural sources (types, READMEs, config) per the **encode-lessons-in-structure** principle skill. Delegate to other skills by path. Don't restate. A workflow you keep hitting but isn't captured → propose a new skill.

**Reply:** summary of the skill, key design decisions, validation notes.
