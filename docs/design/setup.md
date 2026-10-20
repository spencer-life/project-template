# Set up design guidance for a project

Use this during new UI-project setup or when a concrete capability is missing.
Do not reinstall tools each session. Inspect the actual app, available skills,
runtime, package owner, and host first using [skill discovery](../skills.md) and
[stack guidance](../stacks.md). A template clone is not a configured application.

## Select the applicable set

For a new web UI, install or reuse Impeccable and Modern Web Guidance. For React
UI, also install or reuse Vercel React Best Practices. For a new compatible React
app with no established component system, use Fluid as the required foundational
component/interaction system and install or reuse its skill. Preserve an existing
component system unless a change is requested; do not migrate an incompatible
stack just to use Fluid.

| Guidance | Upstream source and native Codex selector | Use |
| --- | --- | --- |
| Impeccable | [pbakaus/impeccable](https://github.com/pbakaus/impeccable), `$impeccable` | Visual/UX direction, critique, and focused refinement |
| Modern Web Guidance | [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance), `$modern-web-guidance` | Search before applicable HTML/CSS/client-side feature implementation; retrieve and apply the relevant guide |
| Fluid Functionalism | [mickadesign/fluid-functionalism](https://github.com/mickadesign/fluid-functionalism), `$fluid-functionalism` | Adopted React interaction system, component composition, and measured motion review |
| React Best Practices | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices), `$vercel-react-best-practices` | React performance; only apply server/framework rules that fit the application |

Composition Patterns, Next.js skills, Building Components, and additional design
reviewers are conditional; [resource routing](resources.md) defines their jobs.
UI/UX Pro Max is optional exploration, not a fifth required installation.

The template already includes the free, MIT-licensed
[TypeUI Fundamentals](../../.agents/skills/typeui-fundamentals/SKILL.md) with its
five references and license. Its project-local metadata allows *selective*
implicit invocation for concrete design-principle gaps; it is not another
required setup step or review pass. Reuse it instead of installing a duplicate
provider. It requires neither a TypeUI account nor a hosted MCP connection.

For every animation or motion task, use the [Emil project-skill recipe](emil-skills.md).
Install or reuse the relevant project-local skills, including implementation and
review guidance when those operations apply. Enable project-local automatic
invocation; do not change global copies or install the entire catalogue.

## Install missing guidance, not a whole catalogue

Reuse one enabled provider per skill. For repeatable repository/Cloud use, prefer
project-scoped upstream installations and commit their reviewed resources and
required licenses. Do not duplicate an enabled plugin with a second installation
without a reason. Do not overwrite customized or user-disabled skills.

The following are setup examples, not commands to run in this neutral template.
Run only the applicable missing installs from the generated repository root.
The skills runner follows the reviewed version in [skill discovery](../skills.md);
check its runtime requirements before use. One-off CLI execution does not change
the project's dependency owner or justify adding a second lockfile.

```sh
# Choose Fluid for a compatible React project using that component system.
npx --yes skills@1.7.0 add mickadesign/fluid-functionalism --skill fluid-functionalism --agent codex --yes --copy

# React guidance is useful independently of the selected component library.
npx --yes skills@1.7.0 add vercel-labs/agent-skills --skill vercel-react-best-practices --agent codex --yes --copy

# Applicable web-platform guidance, without unrelated skills from the same repo.
npx --yes skills@1.7.0 add GoogleChrome/modern-web-guidance --skill modern-web-guidance --agent codex --yes --copy

# Only when an appropriate Impeccable provider is not already available.
npx impeccable install --providers=codex --scope=project --no-hooks
```

For Fluid and selected Emil skills, use project-local copies and apply their
documented `policy.allow_implicit_invocation: true` metadata after installation,
updates, or reuse. Follow [Fluid policy](fluid.md#project-local-automatic-invocation)
and [Emil policy](emil-skills.md#enable-project-local-automatic-invocation).
Carry the required triggers into generated `AGENTS.md`; automatic selection
alone does not guarantee guidance is used. Keep global settings untouched.

Review current installer help/source before executing a changed version. Inspect
what was written, including resources outside the skill folder, and record the
resolved installer version and upstream revision. `skills-lock.json` records
source/content information; it is not an immutable upstream revision pin.
Track the actual selected skill files, references, scripts, and lock data rather
than relying on machine-global paths or dangling symlinks. Keep downloaded
engines, caches, browser binaries, and `node_modules` out of Git.

Impeccable's project installer and the skills CLI are different installers; do
not assume identical outputs. Verify discovery after any required host reload.
Use the provider's full instructions, not just its README. Native selectors can
vary by host/provider; the table gives upstream Codex names, not shell commands.

For Modern Web Guidance, follow the installed skill's search-then-retrieve
commands and version flag. Respect browser targets and documented fallbacks.
Its CLI can send search telemetry; avoid sensitive inputs and use the documented
`DISABLE_TELEMETRY=1` setting for private project queries. A cached tool may work
offline, but a fresh environment still needs its prerequisites and network access.

## Configure the application separately

Once the approved app scaffold and shadcn configuration exist, follow
[the Fluid recipe](fluid.md). Register `@fluid` in that app and install only the
components or blocks needed for one representative screen. Do not put a dummy
`components.json`, React dependencies, or a registry server in the neutral base.

Preserve the [Inter preference](../design.md). The template's shared
`.impeccable/config.json` narrowly exempts Inter from the `overused-font` heuristic;
it does not disable accessibility, contrast, or typography checks. Reconcile that
exception with deliberate project typography when adapting an existing project.
Impeccable's [supported ignore configuration](https://github.com/pbakaus/impeccable)
uses `detector.ignoreValues` entries with a rule, value, and reason.

Start without automatic hooks. Where hooks are useful and supported, enable them
through the selected provider's [hook workflow](workflow.md#enable-applicable-automatic-checks),
review the changes, and complete the host's trust step. Do not pretrust hooks in a
template or mistake installed configuration for observed execution.

## Verify what is actually ready

Confirm skill discovery, needed scripts and runtime access, app registry wiring,
and real project checks separately. For Fluid, distinguish the zero-dependency
stack reader from the browser audit, which also needs Playwright and Chromium.
Do not install browsers or enable hosted CI merely to declare design setup done.

In Codex Cloud, commit the portable guidance and configure any required runtime
or dependency installation in the actual environment. Refresh/publish that
environment when its setup changes; a local global install does not reach Cloud.
In ChatGPT, use available repository/skill tools to read the same guidance;
a repository document alone does not install a ChatGPT plugin or supply execution.
If execution or installation is unavailable, apply reviewed source as authorized
manual guidance and report the specific unverified capability rather than stopping
useful design work. See [environments](../environments.md).

Keep the generated `AGENTS.md` route short: relevant triggers, sources/selectors,
and fallback. Keep product choices in `PRODUCT.md` and visual decisions in the
existing `DESIGN.md` or equivalent. Revisit skills and copied components when
needed; do not run network installers on every task or treat registry code as an
automatically updated package.
