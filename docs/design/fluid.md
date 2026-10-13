# Fluid Functionalism in an application

Fluid has two separate parts: the [agent skill](https://github.com/mickadesign/fluid-functionalism/tree/main/skills/fluid-functionalism)
teaches composition and interaction rules; the existing `@fluid` shadcn registry
supplies source code copied into your application. Neither requires a new registry
repository, a clone of Fluid's demo app, or the entire component catalogue.

## Project-local automatic invocation

Fluid is foundational for new compatible React projects and required guidance
for UI work within an adopted Fluid system. Install or reuse a project-local
copy at `.agents/skills/fluid-functionalism`; do not change global installations
or global Codex settings. Resolve its real path and check that the directory and
its parents are not symlinks escaping the project checkout.

After installation, updates, or reuse, merge the
[policy fragment](../../.template/skills/fluid-functionalism/agents/openai.yaml)
into that project's skill `agents/openai.yaml`. Set
`policy.allow_implicit_invocation` to the YAML boolean `true`, not a quoted
string. Create the file if absent and preserve `interface`, `dependencies`,
and unrelated metadata. Keep the upstream skill body, references, and scripts
unchanged. A disabled or read-only global provider is not a reason to modify it;
use the reviewed project-local copy and report any discovery conflict.

The fragment in this neutral template is inactive until applied beside an
installed `SKILL.md`. Verify the effective metadata and project scope, reload
the host if necessary, and verify discovery. Automatic invocation permits Codex
to select matching guidance; it does not guarantee selection or grant authority
to run commands or make unrelated changes. The project instructions require
loading and applying relevant Fluid guidance even if automatic selection misses
it. Explicit `$fluid-functionalism` selection remains available. If native
invocation is unavailable, apply reviewed manual guidance and report the limit;
follow [skill discovery](../skills.md).

See [OpenAI's metadata reference](https://learn.chatgpt.com/docs/build-skills#optional-metadata).

## Inspect before changing the app

Load the upstream skill and run its `scripts/stack.mjs` with Node against the
actual application directory containing `package.json` and `components.json`.
Resolve the installed skill path rather than assuming a personal absolute path;
in a monorepo, target the relevant app, not automatically the repository root.
The script reads the stack without writing an audit file. If execution is
unavailable, use its documented manual checks and disclose that limitation.

The current [skill source reviewed at 0a0377e](https://github.com/mickadesign/fluid-functionalism/blob/0a0377eaaf4ab248773642ea0f299acc3f7958d7/skills/fluid-functionalism/SKILL.md)
expects React 19, Tailwind CSS 4, `motion` (imports from `motion/react`), and
working shadcn aliases/configuration. The earlier `bf9ece4` source used
`framer-motion`; inspect the actual installed source and dependency graph before
choosing a package or provider. This is not an instruction to migrate existing
apps or update all copied components. Fluid is not restricted to Next.js. On an
incompatible stack, preserve existing components and apply fitting principles;
do not silently upgrade frameworks or install half a dependency tree. Follow
[stack authority and dependency ownership](../stacks.md) for material changes.

Reuse the installed primitive flavor. For a new compatible React project with
no established primitive, this template prefers Base UI; select items such as
`@fluid/base/button`. Existing Radix projects keep items such as
`@fluid/button`, and an explicit project choice wins. Fluid's [registry
README](https://github.com/mickadesign/fluid-functionalism/blob/bf9ece46728035afef54feef6ac67e1f413cc0b0/README.md#pick-a-flavor)
confirms both flavors share an API for primitive-backed components; the
[stack audit](https://github.com/mickadesign/fluid-functionalism/blob/bf9ece46728035afef54feef6ac67e1f413cc0b0/skills/fluid-functionalism/scripts/stack.mjs)
recognizes `@base-ui/react` imports. The upstream no-primitives verdict is
otherwise open to a choice; this template settles it in favor of Base UI. Do not
mix flavors or guess `button-base` registry paths. See the official
[Base UI documentation index](https://base-ui.com/llms.txt) for direct use of
`@base-ui/react`.

## Register, preview, and install selectively

After the approved app is initialized for shadcn, register the upstream registry
in that app. Check the installed [shadcn CLI help](https://ui.shadcn.com/docs/cli)
before using version-dependent preview commands. The examples use this template's
Base UI default; preserve an existing project's established primitive flavor.

```sh
npx shadcn@latest registry add @fluid
npx shadcn@latest view @fluid/base/button
npx shadcn@latest add @fluid/base/button --dry-run
npx shadcn@latest add @fluid/base/button
```

The registry entry is merged into `components.json`; it does not install
every component. The equivalent
[namespace configuration](https://ui.shadcn.com/docs/registry/namespace) is the
following fragment, not a replacement for existing configuration:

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
import { MotionConfig } from "motion/react";

<MotionConfig reducedMotion="user">{/* existing providers and app */}</MotionConfig>
```

The example matches the reviewed current registry. Reuse the provider import
that matches the actual adopted component source; two underlying Framer Motion
copies can split provider context. Avoid duplicate packages/providers and inspect
the resolved dependency graph instead of assuming similarly named imports share
one instance. Test reduced motion,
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
Do not leave used slots omitted, because they fall back to Lucide, or use Lucide UI
icons elsewhere. The [reviewed Hugeicons adapter](https://github.com/mickadesign/fluid-functionalism/blob/0a0377eaaf4ab248773642ea0f299acc3f7958d7/registry/default/lib/icons-hugeicons.tsx)
still maps `play` and `pause` to Lucide; installing `@fluid/icons-hugeicons` alone
does not satisfy this project's rule. Inspect `IconProvider` or `FluidProvider`
and every slot actually rendered by the selected components; supply suitable
Hugeicons overrides or clear text for those used slots. If a component needs no
play/pause control, do not add one just to fill a map. If a selected component
needs a symbol with no suitable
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
The reviewed script accepts a URL and `--widths 1280,390`; optional
`--json <path>` writes measurements. Unlike the stack reader,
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
reviewed 2026-10-07. On 2026-10-13, additionally inspected the
[current skill](https://github.com/mickadesign/fluid-functionalism/blob/0a0377eaaf4ab248773642ea0f299acc3f7958d7/skills/fluid-functionalism/SKILL.md),
[stack/audit guidance](https://github.com/mickadesign/fluid-functionalism/blob/0a0377eaaf4ab248773642ea0f299acc3f7958d7/skills/fluid-functionalism/references/stack-audit.md),
audit prerequisites, and provider/icon source for the compatibility notes above.
This targeted review does not approve every changed registry component. Recheck
installers, selected/transitive registry output, and installed source before any
update; these references do not pin the live registry endpoint.
