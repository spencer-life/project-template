# Maintain the foundation deliberately

`.template/metadata.json` records the source and template version. Initialization
adds the generated project's canonical remote and visibility. The managed-file
checksums protect pre-initialization edits; they are provenance for the packaged
files, not a lock on future application changes.

Changing the template does not update repositories already generated from it.
Review improvements against each project's stack and open scoped update PRs.
Preserve project-specific changes rather than replacing whole files.

For a template update:

1. Review current official docs and the canonical workflow catalog.
2. Update only relevant instructions, pins, and setup behavior. Keep the portable
   workflow in sync intentionally and record the reviewed catalog source.
3. Refresh managed-file SHA-256 values for README.md, ci.yml, and renovate.json
   after their final contents are ready. Increment `version` only with a compatible
   initializer/schema update; do not invalidate initialized projects accidentally.
4. Validate the changed scope. Lint changed Markdown for documentation-only edits;
   run `mise run ci` for setup, task, or validation changes and `mise run security`
   for workflow/security changes. Changes to initialization or its inputs also
   need a generated checkout's dry run and repeated initialization. Verify
   workflow changes on an actual PR.

Remove template-specific material from generated projects only when its checks,
tasks, and documentation are updated together.

Keep the UI icon rule in [design resource routing](design/resources.md#ui-icons)
and retain its link from the [design router](design.md).

Audit changed guidance for conflicts, duplicate policy, unnecessary process or
tool assumptions, and routing gaps. Retain guidance that changes decisions and
operational invariants; use focused conditional references for details that apply
only to particular tasks. Revisit guidance when workflows change, using
[OpenAI's guidance on lean instructions and progressive disclosure](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra).

## Review Actions changes

Review effective permissions for every event. Set workflow permissions to
`contents: read` or `{}`, then grant only the job-level scopes each operation
needs. Pin actions to full commit SHAs with version comments. Pass event-controlled
text through environment variables and validate it; never interpolate it into
shell commands. Do not run fork code with privileged credentials or tokens. Check
that cache keys cover lockfiles and tool versions and that untrusted jobs cannot
poison privileged caches. Bound job runtime with suitable timeouts.

Before changing job topology or adding caches, compare recent job and setup
durations with cache hit rates. Preserve required checks: do not skip a required
workflow by path or branch filters. Use the focused [Actions hardening
guidance](https://github.com/github/awesome-copilot/blob/main/skills/github-actions-hardening/SKILL.md)
and [Actions efficiency guidance](https://github.com/github/awesome-copilot/blob/main/skills/github-actions-efficiency/SKILL.md)
when reviewing changes.
