# Design context and focused iteration

Use [the design router](../design.md) to select relevant work. Reuse one enabled
Impeccable provider and its actual skill directory; a global skill and a plugin
can ship different versions. Load its full `SKILL.md` and only the applicable
playbook. Follow [skill discovery](../skills.md) for invocation and fallbacks;
a repository route is not proof of native activation or tool access.

## Establish and preserve context

Inspect the target surface, product truth, incumbent implementation, design files,
and relevant screenshots before choosing preserve, extend, or redesign.
Refinements preserve identity and behavior. Redesigns preserve product facts and
constraints while establishing a replacement direction. Missing `DESIGN.md`
alone does not mean the project has no established design.

For new UI, complete the applicable [design setup](setup.md). When direction is
unsettled, compare a few meaningfully different options against the user's goals
and recommend one. Use [UI/UX Pro Max](ui-ux-pro-max.md) or other reference tools
only when they help answer that question. Do not turn exploration into mandatory
wireframes, multiple tool imports, or an approval round for every routine choice.
Honor the [stack decision boundary](../stacks.md#add-the-stack-the-project-needs).

For providers supporting it, run their documented context loader once per
session from the project root, using the selected skill's base directory and a
focused target. If execution is unavailable, read existing context directly and
report loader, detector, and hook verification as unavailable. Follow the loaded
version's stale-context instructions; diagnosis does not authorize unrelated
repairs. Read relevant craft guidance immediately before UI edits.

| Record | Ownership |
| --- | --- |
| `PRODUCT.md` | Confirmed goals, users, platform, stack, constraints, and decisions |
| `DESIGN.md` or established design documentation | Shared visual rules, actual tokens, components, and references |
| `.impeccable/design.json` | Generated companion metadata; use the selected tool's writer |
| `.impeccable/surfaces/` | Surface-specific purpose and direction when supported |
| A selected Figma or MagicPath project | Editable design work when used; record its actual URL and status |

Keep these records consistent rather than maintaining conflicting design systems.
Document chosen themes, typography, component/primitive flavor, and meaningful
interaction exceptions. Preserve the deliberate [Inter preference](../design.md).
Keep local consent, caches, credentials, and host trust out of shared records.
[Impeccable context](https://impeccable.style/docs/context/).

Impeccable's current document workflow follows the [Google Labs DESIGN.md format](https://github.com/google-labs-code/design.md).
Retain established project conventions and the selected provider's compatible
schema. When adopting its linter, pin the reviewed `@google/design.md` with the
project's package owner and expose its real command through mise. The upstream
example is `npx @google/design.md lint DESIGN.md`; it validates supported document
and token checks, not the rendered application. Avoid competing token definitions.

## Choose the smallest useful design surface

Start by inspecting the requested scope. For an all-screen review, inventory and
review every reachable screen before edits: purpose, primary action, shared
components, ordinary states, and observed problems. Mark inaccessible screens as
unreviewed. Do not infer the whole app from one polished screenshot. A narrow
component fix needs only its relevant uses and states.

For new UI or substantial redesign, reuse verified product goals, key flows,
constraints, and a small semantic-token foundation. Resolve missing decisions
before multiplying layouts. Classify each surface by its user's purpose: operate
a tool, read information, make a purchase/decision, or experience the work.
A product can contain several surface purposes; its dashboard and marketing page
need not use the same composition. Record the selected direction in the existing
design truth, without requiring a new document format for an established project.

Choose the medium that answers the question. Use a runnable representative screen
for layout, responsiveness, and behavior; use Figma or MagicPath for requested
editable design or useful visual exploration with working access. A screenshot
or generated reference can guide direction but is not tested implementation.
Wireframes and high-fidelity mockups are conditional tools, not mandatory stages.

When direction is unsettled, `$prototype <concrete target and comparison>` can
explore a few meaningfully different versions in isolation. Select and refine
one before integrating it; preserve earlier variants unless removal is requested.
Do not invoke a planning skill merely to repeat settled context or introduce an
unnecessary confirmation gate. The reviewed Emil catalogue has no `prep-for-prod`;
production readiness is the project's verification work, not an invented selector.

Before propagating a substantial pattern, complete one early checkpoint:

1. Render a representative screen or short primary flow with realistic content
   at the intended size. Capture both its normal state and an ordinary expanded
   state: an open row, populated editor, keyboard, sheet, or other likely condition.
   Compare the same theme, data, and viewport/device conditions; include relevant
   small and large targets without manufacturing states the interface does not have.
2. Judge the whole composition: task order, primary action, grouping, typography,
   density, spacing, navigation, and use of the screen. Then inspect controls,
   icons, feedback, and transitions. A technically valid component can still make
   the complete screen confusing or visually weak.
3. Exercise the main task and inspect ordinary content collisions, scrolling,
   focus/touch behavior, and applicable accessibility or motion. A sheet that
   looks good closed has not proved its expanded layout.
4. Resolve material in-scope failures and confirm the affected states before
   applying the pattern to the remaining requested screens. Revise the token or
   component foundation only where the evidence supports it. If evidence is
   unavailable, name the gap; do not report the checkpoint as passed.

This checkpoint reviews the composition before repetition makes a mistake
expensive. Promote recurring validated patterns to shared components, expand
through the requested screen/state inventory, then perform one focused final
review of the affected scope. Use [verification](verification.md) for evidence
and bounded correction; do not run every skill's full audit at each checkpoint.
Small refinements reuse existing context, make the scoped edit, and verify its
actual affected states without repeating setup or exploration.

ChatGPT, Codex, MagicPath, and Figma are available roles and surfaces when useful,
not a fixed handoff chain. This task-specific sequence was informed by a
user-provided screenshot of Lisa Demchenko's design process; its exact post
permalink was not provided. [Lisa's portfolio](https://www.demchenko.design/).
See also OpenAI's [guidance on lean, progressively disclosed instructions](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra).

When using Figma, reuse the existing file/library and conventions. Use native
frames, components, variants, variables, and meaningful responsive/interaction
states rather than describing a flattened image as editable UI. Load the
applicable installed Figma skills before native writes or design-to-code reads.
Inspect actual tool schemas and access; capture-to-design has host limitations.
Use Code Connect or component mappings when they materially improve reuse.
Adapt generated code to the project's components and reconcile meaningful design
changes. If writes are unavailable, report that boundary without claiming the
Figma record was updated. [Figma tool guidance](https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/).

For other design tools, apply the same boundaries: inspect the actual supported
operations, preserve existing work, record the selected artifact, and validate
any exported code in the application rather than treating the export as finished.

## Implement with clear owners

For every animation or motion task, load and apply the relevant
[Emil skills](emil-skills.md), including work within Fluid. Use matching planning,
implementation, and review guidance for the actual task. Preserve the adopted
interaction tokens and resolve conflicts explicitly; do not silently skip the
required guidance or run unrelated skill workflows.

Before applicable web-feature implementation, use Modern Web Guidance to search
and retrieve the relevant platform pattern, checking browser targets/fallbacks.
For an adopted Fluid interface, use its [stack and component recipe](fluid.md),
read the matching craft section, and compose only the pieces that screen needs.
Use React Best Practices for fitting rendering and data-flow concerns, not to
impose Next.js on a Vite app. [Resource routing](resources.md) resolves overlap.

One existing set of tokens and intentional decisions controls the result. A
platform guide is not a reason to swap out an established primitive, nor is a
generic aesthetic warning a reason to replace Inter or retime approved motion.
Correctness and accessibility issues still need evidence-based resolution.

## Choose the relevant Impeccable work

These are agent requests using a supported Codex selector, not shell commands.
Resolve the actual exposed selector and loaded provider first; a namespaced
provider can differ. Supply a concrete target and outcome. `$impeccable` alone
opens that version's routing/menu behavior and does not request implementation.

| Request | Output and boundary |
| --- | --- |
| `$impeccable init` | Capture missing or materially changed product context; reuse confirmed answers. |
| `$impeccable shape <target>` | Discover and present a UX/UI brief; its planning contract confirms and stops, without app code. Use only when that planning output is needed. |
| `$impeccable <concrete new-surface or redesign request>` | Follow the loaded provider's new-work playbook to establish and implement direction when authorized. `shape` is not a synonym for this. |
| `$impeccable document` | Document the design system already present; does not establish missing product truth. |
| `$impeccable extract <target>` | Consolidate proven reusable tokens/components; use after patterns are demonstrated. |
| `$impeccable critique <target>` | Diagnose visual/UX problems and report; do not turn the diagnostic into silent app edits. |
| `$impeccable audit <target>` | Diagnose technical quality such as accessibility and responsive behavior; use native references on native platforms. |
| `$impeccable layout <target>`, `$impeccable typeset <target>`, `$impeccable clarify <target>`, `$impeccable adapt <target>`, or `$impeccable harden <target>` | Implement the matching layout, typography, copy, platform, or state/edge-case findings already in scope. |
| `$impeccable polish <target>` | Finish a coherent direction and close relevant findings; does not substitute for product or composition decisions. |
| `$impeccable live` | Supported browser variant workflow only after actual runtime/overlay capability is verified. |
| `$impeccable doctor` | Requested setup/drift diagnosis and its documented repair boundaries. |

These are alternatives, not a checklist. Inspect the loaded command reference
before use: planning, review, documentation, and application edits have different
contracts. Diagnostics may write reports or plans; do not label them universally
file-read-only. If the user prohibits all writes, use a scoped observational
review where necessary and label it accurately instead of claiming the full
named command ran.

When the user asked for improvements to be implemented, finish the diagnostic
phase, merge duplicate findings, and continue into a separate correction phase
under that existing authority. Do not ask again for ordinary authorized fixes.
An audit-only task stops at findings. Explicit approval, trust, external action,
and merge requirements still apply where the task and host require them.

For motion, use the [platform-specific Emil route](emil-skills.md#select-one-job)
and preserve adopted Fluid behavior. `$animate` is Emil's skill selector;
`$impeccable animate <target>` is a different command. Assign one implementation
owner rather than running both to retime the same control. Fluid measures its
interaction system; Impeccable judges broader composition and UX. Add independent
review only for distinct evidence and consolidate findings before editing.

Impeccable Live needs its documented web runtime and browser support; a runnable
page does not establish an active overlay. The HTML detector and Live do not
verify native app code. Ordinary browser inspection or the applicable native
runtime is the fallback. Report which checks ran and what remains unverified.
[Current playbooks](https://github.com/pbakaus/impeccable), [platform verification](verification.md).

## Enable applicable automatic checks

Hooks are optional project/host setup, not a prerequisite for designing. When
selected and supported, invoke `$impeccable hooks on`, then `$impeccable hooks status`
using the selected provider's playbook. Review generated configuration and
dependencies; do not install duplicate hooks. Host support, executable scripts,
plugin enablement, and hook trust are separate prerequisites.

Where Codex requires it, prepare the actual hook definition for the user's
review/trust step in Settings → Hooks or `/hooks`; never bypass that step or
pretrust hooks in the template. Installing a plugin or writing configuration
does not prove execution. Verify detector output after an applicable edit;
silence is inconclusive. Record configured versus observed checks separately and
use supported manual scans if automatic hooks cannot run.
[Impeccable hooks](https://impeccable.style/docs/hooks/), [OpenAI hook support](https://developers.openai.com/plugins/build/plugins).

Keep detectors focused, preserve intentional choices with narrow supported
exceptions, and retain required quality checks. Do not suppress accessibility
or broad categories merely to produce a clean report. Add browser CI only for
meaningful repeatable coverage, not every optional design tool.

## Preserve a resumable handoff

Keep durable product/design choices in the established records and working
progress in the [current issue or tracked work item](../issues.md). Before a
handoff, context compaction, or completion, record the smallest useful summary:

- Requested outcome and scope; confirmed decisions, constraints, and exclusions.
- Current branch/artifact, work item, and revision; screens/components completed.
- Chosen skills/providers and modes, exact source/version when reviewed, and
  which capabilities were observed versus unavailable.
- Material findings, fixes, evidence links, unresolved decisions, and next action.

Do not copy an entire transcript or cache facts the next agent can inspect live.
The next session reads `AGENTS.md`, follows the matching ordered reads in
`docs/agent-map.json`, checks current source and evidence, and resumes the open
work. It should not repeat settled exploration or treat old captures as current.
Use the user's current delegation preferences and available models; assign
reviewers distinct questions and exact targets instead of conflicting redesigns.
Repository delivery follows [the Git workflow](../git-workflow.md), including
current-head review and its specific merge-approval requirement.

## Workflow overview

![Inspect the requested scope, select task-specific guidance, prove normal and expanded representative states, roll out validated patterns, then confirm and preserve decisions.](flowchart.svg)

[Open the accessible HTML view](flowchart.html). The SVG is the single editable
diagram source; the HTML view does not maintain a second copy.
