# Adapt a generated project

Template initialization applies mechanical, allowlisted identity and template
file changes. It does not infer a product, stack, architecture, or deployment
plan. `.template/metadata.json` with `initialized: true` records that mechanical
step only; it is not evidence that project guidance has been adapted.

After hosted or local initialization, and when a material stack, architecture,
or workflow change affects project guidance, review the actual project and adapt
the affected instructions before calling setup complete. For an already
initialized project, preserve valid project decisions and correct only remaining
template defaults or stale facts.

For UI projects, retain and tailor applicable design references, preserve actual
design context, and adapt the [design route](design.md) to the project. For an
established non-UI project, remove the root design route and unused design docs;
update remaining callers, including links in `docs/stacks.md`. Decide from the
project's scope, not the current task: backend work in a web app still retains
its design guidance. Keep potentially applicable guidance while scope is undecided.

During new UI project setup, follow [UI/UX Pro Max setup](design/ui-ux-pro-max.md)
to install or reuse the original upstream skill on the local Codex machine.
Retain a concise route in the generated `AGENTS.md` for new UI work or unsettled
design direction: upstream source, explicit `$ui-ux-pro-max` invocation, and the
documented availability fallback. Keep the global skill's
`policy.allow_implicit_invocation: false` setting after setup and updates. Use it
to explore the user's design goals before implementation.

Rewrite the generated root `AGENTS.md` for the project rather than appending
an application section to untouched template guidance. Preserve applicable
secrets, validation, and authority rules. Retain [issue](issues.md), [Git workflow](git-workflow.md),
and [skill-discovery](skills.md) routes, or equivalent scoped guidance preserving
skill selection, coherent commits, validated delivery (including local `main`),
and cleanup. Adaptation must not weaken these policies or safeguards.
Remove template creation, local-project creation, and foundation-maintenance
routes from the generated root. Tailor `README.md`, relevant architecture and
setup docs, `CONTRIBUTING.md`, and `SECURITY.md` to actual usage and reporting
routes. Document the chosen stack, runtime and deployment boundaries, supported
mise commands/checks, and durable skill triggers with their source and fallback
only when those choices are established.

If the request is only for a bare foundation or product choices are unresolved,
record that boundary and leave the stack and deployment undecided. Do not invent
commands, tests, services, release steps, or dependencies. Add real application
checks to `mise run ci` only when the project has checks that apply. Before
removing template files or docs, check their references and the checks/tasks
that use them, then update affected docs and validation together.

Run the checks supported by the actual project after adaptation. An explicitly
requested bare foundation can be complete with the stack and deployment
undecided. Report missing required project facts or unavailable required checks
instead of claiming completion.
