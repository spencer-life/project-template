# Fluid Functionalism in an application

Fluid has two separate parts: the [agent skill](https://github.com/mickadesign/fluid-functionalism/tree/main/skills/fluid-functionalism)
teaches composition and interaction rules; the existing `@fluid` shadcn registry
supplies source code copied into your application. Neither requires a new registry
repository, a clone of Fluid's demo app, or the entire component catalogue.

## Explicit-only invocation

Keep Fluid explicit-only. After installing, updating, or choosing to reuse its
installation, merge the [policy fragment](../../.template/skills/fluid-functionalism/agents/openai.yaml)
into that skill's `agents/openai.yaml`. Set `policy.allow_implicit_invocation` to
the YAML boolean `false`, not a quoted string. Create the file if absent; otherwise
preserve all other metadata, including `interface`, `dependencies`, and other
policy keys. Keep the upstream `SKILL.md`, references, and scripts unchanged.

Resolve the actual selected installation path and review the resulting diff.
The fragment stored in `.template/` is not active skill metadata until applied
beside a real installed `SKILL.md`; this template does not install Fluid itself.
Apply only within the authorized installation scope; do not change unrelated
skills or global Codex settings. If the selected provider is read-only or does
not support this policy, report the limitation rather than claiming setup is complete.

Select `$fluid-functionalism` explicitly in the Codex task or authorized delegation
input; other hosts use their supported selector. A generic UI request or a route
in `AGENTS.md` is not explicit selection. Manual guidance is a fallback only after
explicit selection when native invocation is unavailable; follow [skill discovery](../skills.md).
Verify the effective metadata after updates and test explicit selection in the
actual host, reloading when needed. Do not enable implicit invocation to work
around a discovery problem. See [OpenAI's metadata reference](https://learn.chatgpt.com/docs/build-skills#optional-metadata).

## Inspect before changing the app

Load the upstream skill and run its `scripts/stack.mjs` with Node against the
actual application directory containing `package.json` and `components.json`.
Resolve the installed skill path rather than assuming a personal absolute path;
in a monorepo, target the relevant app, not automatically the repository root.
The script reads the stack without writing an audit file. If execution is
unavailable, use its documented manual checks and disclose that limitation.

The reviewed registry expects React 19, Tailwind CSS 4, `framer-motion`, and
working shadcn aliases/configuration. It is not restricted to Next.js. On an
incompatible stack, preserve existing components and apply fitting principles;
do not silently upgrade frameworks or install half a dependency tree. Follow
[stack authority and dependency ownership](../stacks.md) for material changes.

Reuse the installed primitive flavor. Radix uses names such as `@fluid/button`;
Base UI uses `@fluid/base/button`. Inspect the skill's verdict and actual imports;
a shared component importing Base UI is not alone proof that the app uses the
Base flavor. Do not mix flavors or guess `button-base` registry paths.

## Register, preview, and install selectively

After the approved app is initialized for shadcn, register the upstream registry
in that app. Check the installed [shadcn CLI help](https://ui.shadcn.com/docs/cli)
before using version-dependent preview commands. These examples use the Radix
flavor; use `@fluid/base/button` throughout for a Base UI app.

```sh
npx shadcn@latest registry add @fluid
npx shadcn@latest view @fluid/button
npx shadcn@latest add @fluid/button --dry-run
npx shadcn@latest add @fluid/button
```

The registry entry is merged into `components.json`; it does not install every
component. The equivalent [namespace configuration](https://ui.shadcn.com/docs/registry/namespace)
is the following fragment, not a replacement for existing configuration:

```json
{
  "registries": {
    "@fluid": "https://www.fluidfunctionalism.com/r/{name}.json"
  }
}
```

Read the relevant component catalogue and craft section before choosing a
component or block. Prefer an existing block only when its layout matches the
request. Install shared dependencies through the selected item rather than
manually assembling all of Fluid's internal utilities.

Preview all affected files and dependencies, including transitive registry items.
Same-named files may already be customized. Use supported `--diff`/`--view`
previews and review the resulting Git diff. Never use blanket `--overwrite`;
only overwrite files confirmed stock or explicitly approved for replacement.
A noninteractive prompt is a reason to inspect, not permission to destroy work.

The template uses aube as its JS dependency owner. A runner such as `npx` launches
the CLI; shadcn can infer a different package manager from the lockfile. Verify
its installation behavior before applying changes. Preserve the existing owner,
manifest, and lockfile. If the current CLI cannot honor them, use its read-only
inspection output and apply reviewed source/dependencies with the established
tooling instead. Do not invent an unsupported `--no-install` flag or add a
competing lockfile as a workaround. Record the CLI version actually used.

## Keep one visual and interaction system

Start with the project's existing theme, layout, font, icon, and component
choices. Reuse its shadcn tokens; do not create a parallel theme file for Fluid.
Fluid's prescribed motion/craft rules govern the components and custom UI using
that system. They do not require redesigning unrelated surfaces or replacing
intentional stillness with a new signature hover effect.

For an Inter project, load a real variable Inter font including `wght` and `opsz`
axes. Merely declaring `font-family: Inter` is not proof that the font loaded.
With Next's font loader, the upstream example includes `axes: ["opsz"]`; for
self-hosting, verify the actual variable font asset and its weight range. Preserve
its license and do not add font files to the neutral template.

Wrap the app's relevant client tree in the existing motion provider or add the
upstream reduced-motion configuration when missing:

```tsx
import { MotionConfig } from "framer-motion";

<MotionConfig reducedMotion="user">{/* existing providers and app */}</MotionConfig>
```

Avoid duplicate `motion`/`framer-motion` installations. Test reduced motion,
keyboard focus, touch operation, and meaningful state feedback. Fluid's compact
control sizes are a density system, not a universal touch-target requirement;
preserve suitable hit areas and do not label accessible larger controls defects.

Use Fluid's shared spring/exit and type/size utilities when composing within its
system; read `references/custom-motion.md` for custom interactions. Do not copy a
list of timing numbers into project policy. Prefer wrappers and supported APIs
over changing generated internals, and read the installed source before adapting
it. Do not let a second craft skill independently retime the same components.

Fluid supplies Lucide defaults. For a project following the [Hugeicons-only UI
icon policy](resources.md#ui-icons), map every icon slot used by selected Fluid
components to Hugeicons through the documented `IconProvider`/named-slot API.
Do not leave slots omitted, because they fall back to Lucide, or use Lucide UI
icons elsewhere. If a selected component needs a symbol with no suitable
Hugeicons asset, choose a semantically accurate Hugeicons alternative, use clear
text when appropriate, or ask; never substitute a misleading symbol. Verify actual
imports and rendered output; a playground choice or shadcn setting is not proof.
Inspect selected source and the project's dependency owner before changing
packages. Dependency presence alone does not permit rendering icons from another
library; do not add runtime packages as part of this documentation guidance. Use
only official free or appropriately licensed Hugeicons assets.

## Measure without inventing findings

For an interaction audit, read `references/stack-audit.md` and use the bundled
`scripts/audit.mjs` against the safe development/preview route being changed.
The current script accepts a URL and `--widths 1280,390`. Unlike the stack reader,
it requires `playwright-core` resolvable from the script plus a working Chromium.
Reuse compatible browser assets; `CHROME_PATH` is supported. If necessary, prepare
reviewed audit-tool dependencies separately from production runtime dependencies.
Do not claim an audit ran merely because another browser tool is installed.

The audit moves a pointer and exercises controls. Use safe test data, not a live
route with irreversible actions. Validate loading, keyboard/focus, touch, reduced
motion, and overflow with [normal browser checks](verification.md) as well; the
script is not an accessibility or complete application test suite.

Treat measured timings, heights, hover behavior, and layout shifts as evidence,
not automatic defects. Respect intentional exceptions, rank only meaningful
issues, and accept no changes when the evidence supports it. Keep transient
measurements in the task/PR, not a committed cache of stack facts. Durable design
choices belong in the project's existing design record; do not reopen settled
choices each session.

Copied components do not update like a versioned package. For later upstream
changes, review diffs against local customizations, update deliberately, and run
affected checks. Dependency bots do not automatically maintain those source files.

Source review: [Fluid skill and references at bf9ece4](https://github.com/mickadesign/fluid-functionalism/tree/bf9ece46728035afef54feef6ac67e1f413cc0b0/skills/fluid-functionalism),
reviewed 2026-10-07. Recheck changed installers, registry output, and installed
source; this reviewed reference does not pin the live registry endpoint.
