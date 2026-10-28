# Set up design guidance for a project

The [selected full skill packages](../skills.md#bundled-selectors-and-entry-points)
are already in `.agents/skills/`, including their resources. Do not reinstall them
or copy instruction summaries into project docs. Read the selected `SKILL.md`
and applicable references from the actual checkout.

## Select the applicable set

Use Impeccable for UI/UX direction and review, Modern Web Guidance before applicable
web-platform implementation, and React Best Practices for React engineering.
For a compatible new React app without an established component system, use Fluid
as the required component/interaction foundation. Preserve established systems;
do not migrate incompatible stacks just to use a bundled skill.

For every motion task, follow [Emil routing](emil-skills.md). The bundled web
skills cover recurring work; native Expo/Swift and other optional providers are
[conditional resources](resources.md), not installed merely because referenced.
TypeUI fills concrete principle gaps; it does not replace the existing system.
Do not run all reviewers or every command on each edit.

## Configure the application separately

Bundled instructions are not app dependencies. With the approved scaffold and
existing package owner, follow the full Fluid skill and the short
[project-specific Fluid rules](fluid.md). Register/install only selected components
in the real app; do not add a dummy scaffold, registry, Node dependency, or browser
to this neutral foundation. Preserve the [Inter preference](../design.md) and
[UI icon policy](resources.md#ui-icons).

Inspect each selected skill's actual runtime requirements. Impeccable's launcher
may download a versioned engine; Fluid scripts need the runtimes stated in their
source; Agent Browser needs its CLI/browser. Modern Web Guidance's search tool
needs its documented runtime/network; use generic non-sensitive queries and
`DISABLE_TELEMETRY=1` for private project queries. Network or install permission
is separate from skill selection. Use the skill's documented fallback and report
unavailable execution; never claim a script ran from reading its instructions.

For the bundled Impeccable launcher, choose a writable project-local engine cache
before the first context launch when the default home cache is unavailable. From
the project root, the launcher's supported `IMPECCABLE_HOME` override is:

```sh
IMPECCABLE_HOME="$PWD/.repo-state/impeccable" .agents/skills/impeccable/scripts/impeccable context
```

Use the same override for later launcher calls in that project. The cache is
ignored local state, not a change to the bundled skill or global configuration.
The launcher still needs an available engine or permitted network access for its
version-pinned, checksum-verified download. If the launch fails, follow the
selected skill's required failure message and direct-context fallback; report
what actually ran and any remaining runtime or network limitation.

Start without automatic hooks. Enable only reviewed project-local hooks when
within scope, with host trust and existing ownership checked through the
[hook workflow](workflow.md#enable-applicable-automatic-checks). No template hook
or subagent registration is implied by copying reference files.

## Verify what is actually ready

Check pristine package integrity, native discovery, runtime access, application
wiring, and actual behavior separately. Codex can select a bundled skill; ChatGPT
can read the same full source through its repository connector when native
selection is unavailable, subject to the skill's invocation restrictions.
A repository directory is not a ChatGPT plugin. Follow [environment setup](../environments.md).

Preserve upstream metadata exactly. Do not add `allow_implicit_invocation`
overrides, edit explicit-only flags, or change global copies. Missing optional
metadata is not an incomplete skill. Read [skill maintenance](../skills-maintenance.md)
only for a real missing provider or reviewed update. Product/design decisions stay
in existing project records; upstream workflows stay in their full skill packages.
