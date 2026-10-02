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
4. Run `mise run ci` and `mise run security`, then verify a generated checkout's
   dry run and repeated initialization. Verify workflow changes on an actual PR.

Remove template-specific material from generated projects only when its checks,
tasks, and documentation are updated together. Keep `AGENTS.md` short and factual;
put growing stack details in scoped instructions or focused docs.
