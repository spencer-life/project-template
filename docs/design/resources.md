# Design resource routing

Use this selectively. Check session skill metadata, integrations, and dependencies;
follow [skill discovery](../skills.md) for invocation and fallbacks. A reference
does not mean a tool is installed, enabled, or callable. Use [design setup](setup.md)
for missing applicable skills instead of installing whole catalogues.

## UI icons

For new projects without an established icon system, use Hugeicons as the only
UI icon library. Preserve an existing project's approved icon system unless a
migration is requested; record that project-specific choice. Choose official
free assets, or assets already covered by the project's valid Hugeicons license
and permitted for its use; do not acquire paid assets for template work.
In a Hugeicons project, do not use another icon library, emoji as UI icons, or
hand-drawn, generated, or custom SVG UI icons. If a needed symbol is missing,
choose a semantically accurate Hugeicons alternative, use clear text when
appropriate, or ask before using another source. Never use a misleading icon
just to satisfy the library rule. Give interactive icons accessible names and
preserve meaningful text/context; decorative icons must not add redundant
screen-reader output. This rule covers interface icons only; artwork,
logos, charts and diagrams, and ordinary chat-status emojis are outside its
scope. See the official [Hugeicons library](https://hugeicons.com/icons) and
[license](https://hugeicons.com/faq/general/license).

## Owners and overlap

| Resource | Trigger and responsibility |
| --- | --- |
| [Impeccable](https://impeccable.style/docs/) | Visual/UX direction, layout, hierarchy, content, critique, and focused finishing. Preserve deliberate project decisions and use one enabled provider. |
| [Fluid Functionalism](https://github.com/mickadesign/fluid-functionalism) | Adopted React interaction system, registry composition, custom motion beside its components, and measured interaction review. Follow the [Fluid recipe](fluid.md). |
| [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance) | Search/retrieve relevant browser-native implementation guidance before applicable web-feature work. Respect the actual browser targets and component architecture. |
| [Vercel React Best Practices](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices) | React rendering, data flow, and performance. Server/Next.js rules apply only where that architecture exists. |

Overlap does not require duplicate full reviews. Use one owner for each decision:
Fluid governs adopted interaction tokens/behavior; Impeccable critiques the
broader experience; platform guidance informs correct browser implementation;
React guidance addresses relevant engineering. Share evidence and merge duplicate
findings rather than letting each reviewer redesign the same control.

Product requirements and deliberate project decisions outrank generic aesthetic
heuristics. Inter is the [intentional starting font](../design.md). A supported
narrow exception is preferable to replacing it for uniqueness. This is not an
exception from semantics, readability, contrast, keyboard access, or other real
correctness requirements. For a conflict, inspect the implementation and explain
the actual tradeoff rather than averaging incompatible rules.

## Conditional design and architecture resources

| Resource | Use only when it fills this need |
| --- | --- |
| [UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Optional exploration of unresolved style, palette, typography, or product patterns. Follow [upstream setup and exploration](ui-ux-pro-max.md); preserve explicit-only settings. |
| Figma / MagicPath | Requested editable design, useful variants, or existing design context with working access. They are not implementation gates. Follow [workflow](workflow.md). |
| [Vercel Composition Patterns](https://github.com/vercel-labs/agent-skills/tree/main/skills/composition-patterns) | Reusable React APIs, compound components, and provider boundaries; not a reason to abstract a one-off screen. |
| [Building Components](https://github.com/vercel/components.build) | Deliberate reusable primitives, component libraries, or design-system distribution, not every application button. |
| [Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines) | On-demand lightweight checklist or a specific gap; not an additional full audit when the same evidence is already covered. |
| [Next.js skills](https://github.com/vercel/next.js/tree/canary/skills) | Next.js only, matched to installed version; canary does not establish production compatibility. |
| Vercel hosting/optimization guidance | Projects actually using Vercel and a relevant hosting issue; separate from general UI design. |
| [Tinte](https://github.com/Railly/tinte) | Optional semantic theme/token reference; preserve the existing brand. |
| [UI Taste](https://github.com/uizze/uizze) | Optional second opinion, not a competing default design system. |
| [Diagram Design](https://github.com/cathrynlavery/diagram-design) | Useful diagrams with readable prose and editable source, not mandatory artifacts. |
| [DESIGN.md](https://github.com/google-labs-code/design.md) / `PRODUCT.md` | Durable visual decisions and verified product context; retain established conventions and verify schema support. |

Do not uninstall or change invocation policy for existing skills just because
this route does not select them for a task. A smaller active set does not require
rewriting the user's global configuration.

## Stack layers

For stack choice and authority, follow [Stacks](../stacks.md#add-the-stack-the-project-needs).

| Layer | Conditional examples and boundary |
| --- | --- |
| App framework | Plain HTML/CSS/JS for small static work; Astro for content-led sites; React with Vite for client-side React; Next.js or TanStack Start when React server/full-stack needs justify them; Vue/Nuxt or Svelte/SvelteKit when ecosystem and deployment fit. |
| Build tool | Vite is a build tool for Vite ecosystems, not a Next.js builder replacement. Vite Plus is a broader toolchain: check its [guide](https://viteplus.dev/guide/), [local CLI](https://viteplus.dev/guide/local-cli), and [upgrade](https://viteplus.dev/guide/upgrade-project) against the current environment. |
| Styling and components | CSS/modules, Tailwind, Base UI or Radix primitives, shadcn/ui, or the existing approved system. For compatible new React projects without an established primitive, prefer Fluid's Base UI flavor. |
| Feature dependencies | Add only for a concrete need after checking compatibility and existing ownership; avoid overlapping state, routing, motion, and form systems. |

For compatible new React projects without an established component system, prefer
React + Vite + Tailwind with Fluid's Base UI flavor. Base UI's direct React
package is [`@base-ui/react`](https://base-ui.com/llms.txt); when using Fluid,
select registry items under `@fluid/base/...`. Preserve existing Radix projects
and other established systems; this preference does not trigger migrations. It
is guidance only: the neutral template does not install application UI packages.
Vite Plus can manage Node/package tooling and overlap with mise, aube, and pnpm.
Preserve established runtime/package ownership and use version-matched official
documentation for the chosen framework and dependencies.

## Components, motion, and verification tools

| Resource | Route |
| --- | --- |
| [shadcn CLI](https://ui.shadcn.com/docs/cli) and skill/MCP | Inspect registry items and transitive changes before installing. A checklist suggests checks; actual project lint/type/test commands execute them. |
| [Emil's skills](emil-skills.md) | Required relevant guidance for every animation or motion task, including Fluid and native work. Enable project-local automatic invocation, preserve task authority, and reconcile guidance with adopted Fluid tokens rather than adding a competing system. |
| [Animation Playground](https://animation-playground-murex.vercel.app/) | Reusable motion recipes to adapt alongside Emil's principles; inspect the full recipe, use/avoid guidance, reduced-motion behavior, dependencies, and sources first. See [motion examples](emil-skills.md#reusable-motion-examples). |
| [Motion](https://motion.dev/docs) | Existing UI gesture, spring, layout, or exit-transition needs; see [performance](https://motion.dev/docs/performance) and [accessibility](https://motion.dev/docs/react-accessibility). Avoid duplicate packages/providers. |
| [GSAP](https://gsap.com/docs/v3/) | Complex timeline, scroll, or SVG work justified by the design; preserve an existing choice. |
| [Storybook](https://storybook.js.org/docs) | Existing Storybook or a component-heavy system needing isolated states; complements integrated app checks. |
| [JSON Render](https://json-render.dev/docs) | Schema/catalog-driven generated UI when the product requires it, not ordinary component work. |
| [Agent Eval](https://github.com/vercel-labs/agent-eval) | Agent behavior/routing evaluation, not routine UI QA. |

Outside an adopted motion system, use CSS for simple transitions, Web Animations
API for small programmatic effects, Motion for UI gestures/layout, and GSAP for
complex timelines or scroll/SVG when warranted. Prefer opacity/transforms when
suitable, respect reduced motion, and measure the result. Library-specific rules
are not universal browser or accessibility rules.

### Motion restraint

For every animation or motion task, apply the relevant [Emil guidance](emil-skills.md).
For adopted Fluid components, preserve Fluid's interaction tokens and behavior;
reconcile conflicting recommendations explicitly rather than applying competing
timing systems. Keep interaction feedback responsive and text, controls, important
edges, and action outcomes clear. Choose duration for the actual purpose; longer
storytelling or ambient motion is not automatically a defect.

Gooey blends and motion blur are contextual techniques, not default requirements.
Use them only when they clarify an approved effect, remain legible and perform
well; related shapes separating or genuinely fast movement are examples, not
reasons to add effects to ordinary controls. Honor `prefers-reduced-motion`:
remove nonessential movement, gooey effects, and blur, and communicate state
without motion or through suitable restrained feedback. Essential actions and
feedback must remain clear with reduced motion enabled.

Use Find Skills for concrete gaps, Context7 for current APIs, and Exa for broader
research when available. Prefer official docs/upstream source and publisher
llms.txt indexes. [Verification](verification.md) owns browser selection, host
limits, accessibility, and evidence. Fluid's [audit guidance](fluid.md#measure-without-inventing-findings)
adds interaction measurements, not a replacement for those checks.
