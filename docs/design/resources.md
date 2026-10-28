# Design resource routing

Use the [bundled skill index](../skills.md) for exact local selectors and files.
This guide owns project choices and optional resources, not a second installation
catalogue. Read only task-relevant guidance. Referenced integrations and optional
skills are not automatically installed; inspect actual tools and dependencies.
Use [design setup](setup.md) for application wiring and runtime readiness.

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
| [Impeccable](https://impeccable.style/docs/) — `$impeccable <request>` | Visual/UX direction, layout, hierarchy, content, critique, and focused finishing. Preserve deliberate project decisions and use one enabled provider. See [command contracts](workflow.md#choose-the-relevant-impeccable-work). |
| [Fluid Functionalism](https://github.com/mickadesign/fluid-functionalism) — `$fluid-functionalism` | Required for new compatible React UI without an established system, and for adopted Fluid work. Owns registry composition, custom motion and measured interaction review. Follow the [Fluid recipe](fluid.md). |
| [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance) — `$modern-web-guidance` | Search, then retrieve the selected browser-native pattern before applicable web-feature work. Use the loaded skill's version flag and respect browser targets/fallbacks. See [setup](setup.md). |
| [Vercel React Best Practices](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices) — `$vercel-react-best-practices` | React rendering, data flow, and performance. Read applicable rules; server/Next.js rules apply only where that architecture exists. |

Selectors above and below are Codex agent requests, not executables. Verify the
actual exposed provider and invocation metadata; a documented name is not proof
of native activation. Reuse a selected installed skill or read its full source
and needed references as the [authorized manual fallback](../skills.md).
Shell tools have separate prerequisites, commands, and write boundaries.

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
| [UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) — `$ui-ux-pro-max` | Optional unresolved style/palette/type/product exploration. Follow [setup and search](ui-ux-pro-max.md); preserve explicit-only settings. Search reports candidates; persistence writes design records. |
| [TypeUI Fundamentals](../../.agents/skills/typeui-fundamentals/SKILL.md) — `$typeui-fundamentals` | Optional MIT-licensed project-local reference when the chosen system is silent about a concrete hierarchy, spacing, typography, control-state, touch, feedback, or accessibility decision. Load its relevant module **after** existing design rules. Treat opinionated defaults as guidance, not mandates; preserve tokens, Fluid components, motion owners, and verified product behavior. Do not invoke for every UI task or as a duplicate full audit. No paid TypeUI MCP is installed. |
| Figma / MagicPath | Use MagicPath early by default for new screens or substantial visual/layout changes, with practical exceptions and recorded evidence; follow [the workflow](workflow.md#use-magicpath-early). Use Figma for requested editable design or existing context. Inspect actual access, tool schemas and target revision. |
| [Vercel Composition Patterns](https://github.com/vercel-labs/agent-skills/tree/main/skills/composition-patterns) — `$vercel-composition-patterns` | Reusable React APIs, compound components, and provider boundaries; not a reason to abstract a one-off screen. Match React-version-specific rules. |
| [Building Components](https://github.com/vercel/components.build) — `$building-components` | Deliberate reusable primitives, component libraries, accessibility/API design, and distribution. Read applicable references; the skill does not authorize package publication. |
| [Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines) — `$web-design-guidelines <target>` | Vercel's skill fetches current guidelines and reports source findings. Use for a specific gap, not another full audit of the same evidence. The selector is not `$web-interface-guidelines`. |
| [Next.js skills](https://github.com/vercel/next.js/tree/canary/skills) | Next.js only. Read the selected installed-version-compatible `SKILL.md` and its metadata; no universal `$nextjs` selector is implied. Canary discovery does not establish compatibility. |
| Vercel hosting/optimization guidance | Relevant hosting work on Vercel. Use the exposed documentation/plugin tools; discovery is separate from deployment authority. |
| [Tinte](https://github.com/Railly/tinte) — `$tinte` | Optional semantic theme/token reference. Theme reads, app-theme installation, screenshot upload, and plugin generation are different operations; select only the needed one and preserve the existing brand/tokens. |
| [UI Taste / Uizze](https://github.com/uizze/uizze) — `$anti-ui-slop` | Current linked router for an optional second opinion. Audit/build/polish have different contracts; do not infer a `$ui-taste` selector or install sibling skills automatically. Preserve the chosen direction. |
| [Diagram Design](https://github.com/cathrynlavery/diagram-design) — `$diagram-design` | Useful editable HTML/SVG diagrams. Load its export reference before an export; do not invent a generated file or make diagrams mandatory. |
| [DESIGN.md](https://github.com/google-labs-code/design.md) / `PRODUCT.md` | Durable visual decisions and verified product context; retain established conventions and verify schema support. |

Do not uninstall or change invocation policy for existing skills just because
this route does not select them for a task. A smaller active set does not require
rewriting the user's global configuration.

Selector/source review on 2026-10-13: [Vercel skills](https://github.com/vercel-labs/agent-skills/tree/063bee94c3f4df8453406c830b0a7df0f2860278/skills),
[Building Components](https://github.com/vercel/components.build/blob/ba727450437385af662810329fa19896215f76d5/skills/building-components/SKILL.md),
[Tinte](https://github.com/Railly/tinte/blob/7905be3e62819faa4db312d2cbcd0e2991326d0a/skills/tinte/SKILL.md),
[Uizze](https://github.com/uizze/uizze/blob/40b0ee439ba88aecb65d68bcb379da0e716b899e/skills/anti-ui-slop/SKILL.md),
and [Diagram Design](https://github.com/cathrynlavery/diagram-design/blob/4335a99835f568bbc7eb45ff3a38abbf04eaab18/skills/diagram-design/SKILL.md).
These references establish source names/contracts, not an installation or host
capability. Recheck the selected version when using or updating it.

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
| [shadcn CLI](https://ui.shadcn.com/docs/cli) and skill/MCP | The full skill is bundled; its CLI runtime is separate. Load available matching host/manual guidance; inspect `info --json`, component docs and `view`, then supported dry-run/diff previews before changes. Fluid uses this registry tooling; follow its [component ownership rules](fluid.md#register-preview-and-install-selectively). The [reviewed skill](https://github.com/shadcn-ui/ui/blob/main/skills/shadcn/SKILL.md) is named `shadcn` but sets `user-invocable: false`; do not promise a universally callable `$shadcn`. Registry/config/component installs write files and dependencies. A checklist does not run checks. |
| [Emil's skills](emil-skills.md) | Required relevant guidance for every animation or motion task, including Fluid and native work. Preserve full upstream packages and invocation restrictions, task authority, and adopted Fluid tokens rather than adding a competing system. |
| [Animation Playground](https://animation-playground-murex.vercel.app/) | Reusable motion recipes to adapt alongside Emil's principles; inspect the full recipe, use/avoid guidance, reduced-motion behavior, dependencies, and sources first. See [motion examples](emil-skills.md#reusable-motion-examples). |
| [Motion](https://motion.dev/docs) | Application animation library, not a bundled skill. Reuse for UI gesture, spring, layout, or exit-transition needs; see [performance](https://motion.dev/docs/performance) and [accessibility](https://motion.dev/docs/react-accessibility). Avoid duplicate packages/providers and apply [version-aware performance guidance](emil-skills.md#resolve-overlap-without-editing-the-skills). |
| [GSAP](https://gsap.com/docs/v3/) | Application animation library with eight bundled, pinned GSAP guidance skills (`$gsap-core`, `$gsap-frameworks`, `$gsap-performance`, `$gsap-plugins`, `$gsap-react`, `$gsap-scrolltrigger`, `$gsap-timeline`, `$gsap-utils`). Select only matching skills for complex timeline, scroll, or SVG work; preserve an existing choice and follow its integration/cleanup guidance. |
| [Storybook](https://storybook.js.org/docs) | Existing Storybook or a component-heavy system needing isolated states; complements integrated app checks. |
| [JSON Render](https://json-render.dev/docs) | Schema/catalog-driven generated UI when the product requires it, not ordinary component work. |
| [Agent Eval](https://github.com/vercel-labs/agent-eval) | Agent behavior/routing evaluation, not routine UI QA. |

For web UI outside an adopted motion system, use CSS for simple transitions, Web Animations
API for small programmatic effects, Motion for UI gestures/layout, and GSAP for
complex timelines or scroll/SVG when warranted. Prefer opacity/transforms when
suitable, respect reduced motion, and measure the result. Library-specific rules
are not universal browser or accessibility rules.

Keep one animation owner for each element/property during an interaction. An
app can use Motion for its controls and a separately scoped GSAP scene, but CSS,
Motion, and GSAP must not compete to write the same transform or other property.
When another engine is justified, isolate its target in a wrapper or subtree and
verify composed transforms, layout measurement, interruption, and cleanup. Reuse
the framework's established lifecycle integration; see [GSAP with React](https://gsap.com/resources/React/).

Reduced-motion handling must cover each owner. `MotionConfig` governs Motion
components; it does not configure CSS, WAAPI, or GSAP. Verify those paths and
non-transform effects separately rather than treating one provider as a complete
accessibility check. See [Motion's accessibility scope](https://motion.dev/docs/react-accessibility).

The bundled `gsap-scrolltrigger` horizontal-scroll example contains an undefined
`Max.max`, assigns a pixel distance to `xPercent`, and omits `scrub`; do not copy
it as written.
Use the [GSAP ScrollTrigger documentation](https://gsap.com/docs/v3/Plugins/ScrollTrigger/)
and calculate movement in units appropriate to the actual layout; tie the tween
to scroll progress when that is intended. For
`containerAnimation`, use a linear ease and account for the documented limits on
pinning and snapping. Verify movement and reduced-motion behavior in the app.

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
llms.txt indexes. Use the actual discovery tool schemas: resolve a Context7
library ID before querying its docs, and use Exa/search for unresolved research.
Neither is a design-system owner. For substantive JS/TS dependency guidance,
follow the existing [Intent route](../stacks.md); do not add a second instruction
loader or hooks merely for UI work. [Verification](verification.md) owns browser selection, host
limits, accessibility, and evidence. Fluid's [audit guidance](fluid.md#measure-without-inventing-findings)
adds interaction measurements, not a replacement for those checks.
