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

Use a runnable representative screen when interaction, layout responsiveness,
or actual component behavior is the question. Use Figma or MagicPath when editable
visual exploration or a requested design artifact is the goal and the tools have
working access. A screenshot or generated reference can guide direction but is
not an editable interface or tested implementation. Do not require a round trip
through every design tool before writing code.

Start with realistic content and the important states. Resolve the direction on
one screen or flow before expanding across the application. Small refinements
can use existing context and go straight to a scoped edit and verification.
Preserve earlier variants unless their removal is requested. Record useful
references and decisions so the next session does not restart exploration.

When a new UI or substantial redesign has an unsettled direction, explicitly
invoke `$prototype` when that skill is available to compare a few meaningfully
different versions of one representative piece or screen. Keep exploration
isolated, then select and refine the strongest direction before integrating it.
For motion, use `$animate` for details such as easing and timing while preserving
project tokens and Fluid behavior. Before shipping, check performance,
accessibility, mobile/responsive behavior, and reduced motion with the project's
actual checks and the [verification guide](verification.md). The reviewed
[Emil catalogue](https://github.com/emilkowalski/skills/tree/e8a175de22ae1e49370fc144c1f3bb9aeedf988d)
includes `prototype`, `animate`, and `mobile-native`, but no `prep-for-prod`;
production readiness is a project verification step, not an invented skill
command. Small refinements can skip exploration and go straight to a scoped edit
and affected checks.

For new UI or a substantial redesign, establish the product goals, users,
constraints, key flows, and a small semantic-token foundation before expanding
the design. These outcomes are required; reuse verified existing answers instead
of repeating research. Resolve one representative screen or flow first. When
implementation is in scope, validate it with real content, important states,
responsive behavior, accessibility, and relevant motion checks before expanding.

Wireframes and separate high-fidelity mockups are conditional tools: use them
when they resolve uncertainty or improve review, not as mandatory deliverables.
If an outcome is inapplicable or blocked, record the concrete scope reason or
missing evidence rather than silently skipping it. Revise the foundation from
what the representative screen proves and promote only recurring validated
patterns to shared components. For motion work, always apply the relevant
[Emil guidance](emil-skills.md) and preserve adopted Fluid behavior.
Stop at the agreed scope. Small refinements use existing context and a scoped
edit with affected validation, without repeating the full setup sequence.

ChatGPT can clarify goals and trade-offs; Codex can inspect and implement in the
existing stack; MagicPath and Impeccable can support scoped exploration and
critique; Figma can support editable design when useful and available. These
are options, not prerequisites. This sequence is informed by a user-provided
screenshot of Lisa Demchenko's design process; its exact post permalink was not
provided. [Lisa's portfolio](https://www.demchenko.design/). For the same
task-specific approach to instructions, see OpenAI's
[guidance on lean, progressively disclosed instructions](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra).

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

These are agent requests using a supported Codex skill selector, not shell
commands. Use the actual exposed selector if the provider is namespaced.

| Request | When it fits |
| --- | --- |
| `$impeccable init` | Capture missing or materially changed product context |
| `$impeccable shape` or new-work playbook | Establish a new surface or redesign direction |
| `$impeccable document` | Capture the design system already present in code |
| `$impeccable extract` | Consolidate proven reusable tokens/components when needed |
| `$impeccable live` / supported variant commands | Iterate alternatives with verified runtime/browser support |
| `$impeccable critique` / `$impeccable audit` | Visual/UX review or technical quality review |
| Targeted refinement, then `$impeccable polish` | Resolve actual findings and finish within scope |
| `$impeccable doctor` | Requested setup/drift diagnosis with its documented repair boundaries |

These are alternatives for a task, not a checklist to execute in full. For Fluid
motion, use its measured review; for composition, hierarchy, content, and broader
UX use Impeccable. Combine duplicate findings and recheck changed behavior. Add
independent technical or visual review when it provides different evidence.
[Current playbooks](https://github.com/pbakaus/impeccable), [browser verification](verification.md).

Impeccable Live needs its documented runtime/browser support; a runnable page
alone does not establish an active overlay. Ordinary browser inspection is the
fallback. Report exactly which checks ran and what remains unverified.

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

## Workflow overview

![Read context, explore only when needed, implement one representative flow with task-specific guidance, verify the experience, and preserve the decisions.](flowchart.svg)

[Open the accessible HTML view](flowchart.html). The SVG is the single editable
diagram source; the HTML view does not maintain a second copy.
