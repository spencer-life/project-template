# Design resource routing

Use this selectively. Check session skill metadata, integrations, and dependencies;
follow [skill discovery](../skills.md) for invocation and fallbacks. A reference
does not mean a tool is installed, enabled, or callable.

## Workflow owners

| Resource | Trigger and responsibility |
| --- | --- |
| [UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | New UI repository setup and early exploration of styles, palettes, typography, and product patterns from user goals. Use the original upstream skill; follow [setup and exploration](ui-ux-pro-max.md). |
| [Impeccable](https://impeccable.style/docs/) | Default workflow for applicable UI design, iteration, critique, and polish. Load enabled skill guidance and relevant stages; generated context and checks supplement project truth. |
| [Figma MCP](https://developers.figma.com/docs/figma-mcp-server/) | Substantial design with available access: editable frames, components, variables, states, and design context. Follow installed Figma skill prerequisites. |
| [Tinte](https://github.com/Railly/tinte) | Optional semantic theme/token reference; preserve the existing brand. |
| [UI Taste](https://github.com/uizze/uizze) | Optional second opinion, not a competing default to Impeccable. |
| [Diagram Design](https://github.com/cathrynlavery/diagram-design) | Use the available skill for useful flowcharts, architecture, or process diagrams; keep readable prose and editable source alongside figures. |
| [DESIGN.md](https://github.com/google-labs-code/design.md) | Durable project visual decisions when appropriate; verify current source and lint support. |
| PRODUCT.md | Verified user, goal, task, and constraint context when the project uses this convention. |

## Stack layers

For stack choice and authority, follow [Stacks](../stacks.md#add-the-stack-the-project-needs).

| Layer | Conditional examples and boundary |
| --- | --- |
| App framework | Plain HTML/CSS/JS for small static work; Astro for content-led sites; React with Vite for client-side React; Next.js or TanStack Start when React server/full-stack needs justify them; Vue/Nuxt or Svelte/SvelteKit when ecosystem and deployment fit. |
| Build tool | Vite is a build tool for Vite ecosystems, not a Next.js builder replacement. Vite Plus is a broader toolchain: check its [guide](https://viteplus.dev/guide/), [local CLI](https://viteplus.dev/guide/local-cli), and [upgrade](https://viteplus.dev/guide/upgrade-project) against the current environment. |
| Styling and components | Tailwind, CSS/modules, Radix Primitives, shadcn/ui, or the existing approved system. Distinguish styling from primitives and pre-styled components. |
| Feature dependencies | Add only for a concrete need after checking compatibility and existing ownership; avoid overlapping state, routing, motion, and form systems. |

React + Vite + Tailwind + Radix is a preference, not a mandatory combination.
Vite Plus can manage Node/package tooling and overlap with mise, aube, and pnpm.
Preserve established runtime/package ownership; verify compatibility before
changes, and do not migrate or hand runtime management to vp automatically.

Use version-matched official docs for the chosen layer: [React](https://react.dev/),
[Next.js](https://nextjs.org/docs), [Astro](https://docs.astro.build/),
[Svelte](https://svelte.dev/docs), [SvelteKit](https://svelte.dev/docs/kit),
[Vite](https://vite.dev/guide/), [Vue](https://vuejs.org/guide/),
[Nuxt](https://nuxt.com/docs), [Tailwind](https://tailwindcss.com/docs/),
[Radix](https://www.radix-ui.com/primitives/docs/overview/introduction), and
[shadcn/ui](https://ui.shadcn.com/docs).

## Implementation and review skills

Load the actual matching skill only for its trigger, available host, and project
version. Settle conflicting library choices first; project decisions prevail.

| Resource | Route |
| --- | --- |
| [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills) | React: react-best-practices for performance; composition-patterns for component/API architecture. These inform implementation, not product design. |
| Web Interface Guidelines | Interaction, semantics, and accessibility review; overlaps with Impeccable audits. Use relevant checks once. Verify canonical [guidelines source](https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md). |
| [Next.js skills](https://github.com/vercel/next.js/tree/canary/skills) | Next.js only, matched to installed version; canary does not establish deployed-version compatibility. |
| [shadcn CLI](https://ui.shadcn.com/docs/cli) and skill/MCP | Discover, inspect, preview, and apply registry components within the approved system. The MCP audit checklist supplies review prompts; project lint/type/test commands execute checks. |
| [Emil's skills](https://github.com/emilkowalski/skills) | emil-design-eng: craft; pick-ui-library: new library choice (settle first); prototype: requested selectable variants; find-animation-opportunities: read-only audit; animate: implementation; review-animations: diff review; improve-animations: audit/plans. apple-design: gestures; animate-expo: Expo; write-swift: Swift; animation-vocabulary: motion term lookup; ask-sonner: React Sonner. |
| [Motion](https://motion.dev/docs) | UI spring, layout, gestures, or exit transitions; see [performance](https://motion.dev/docs/performance) and [React accessibility](https://motion.dev/docs/react-accessibility). |
| [GSAP](https://gsap.com/docs/v3/) | Complex timeline, scroll, or SVG work. Respect existing choice and verified guidance; do not guess a canonical skill owner. |
| [Storybook](https://storybook.js.org/docs) | Existing Storybook, component-heavy systems, or isolated states; complements integrated app checks. |
| [JSON Render](https://json-render.dev/docs) | Product needs schema/catalog-driven generated UI, not general component work. |
| [Agent Eval](https://github.com/vercel-labs/agent-eval) | Agent behavior/routing evaluation, not routine UI QA. |

Choose motion by purpose and existing stack: CSS for simple transitions, Web
Animations API for small programmatic effects, Motion for UI gestures/layout,
GSAP for complex timelines or scroll/SVG. Prefer opacity/transforms when suitable
and measure actual behavior; library-specific claims are not universal rules.

## Discovery and browser checks

Use Find Skills for concrete gaps, Context7 for current APIs, and Exa for broader
research when available. Prefer official docs/upstream source and publisher
llms.txt indexes. [Verification guidance](verification.md) owns browser selection,
host limits, review roles, and checks. It links [Agent Browser](https://agent-browser.dev/),
[Annotations Extensibility](https://learn.chatgpt.com/docs/annotations-extensibility),
and WebMCP resources, whose website integrations have distinct responsibilities.
