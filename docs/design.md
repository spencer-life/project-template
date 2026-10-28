# Design and UI work

This route and its linked documents are the project's standing design workflow.
The user supplies the task, scope, and useful references; a separate design-process
handoff is not required. Keep accepted project-specific choices in `DESIGN.md` or
the established design record. Reconcile relevant supplied guidance here or in
that record instead of maintaining competing instructions. Use the
[scenario entry points](design/workflow.md#start-from-the-requested-outcome) to begin.

Start from the product, existing interface, and requested scope. Preserve an
established design unless a redesign is requested. For new UI without a chosen
font, start with **Inter**; it is an intentional preference, not a defect to
replace for novelty. Project-specific typography and explicit user choices win.

Follow the [design workflow](design/workflow.md) for every UI task. Review the
requested screen/flow inventory first, prove a representative normal and ordinary
expanded state before propagating substantial changes, then verify the affected
scope. Small refinements use the short path. An audit-only request produces
findings; a request to implement improvements continues through scoped fixes and
confirmation without a new routine approval round.

Use distinct guidance for distinct decisions: Impeccable for visual/UX judgment,
Fluid Functionalism for the adopted interaction system, Modern Web Guidance for
browser implementation, and React Best Practices for React performance. Load
only what the task needs, not every skill or every audit on every edit.
For a concrete gap in UI hierarchy, spacing, typography, control affordances,
feedback, or accessibility, optionally consult the project-local
[TypeUI Fundamentals skill](../.agents/skills/typeui-fundamentals/SKILL.md).
Load the existing design system first, then only the relevant TypeUI reference;
it does not choose project tokens, replace primitives, or perform an additional
whole-app audit. See [resource routing](design/resources.md).
For any animation or motion work, always load and apply the relevant
[Emil guidance](design/emil-skills.md), including work within Fluid. Preserve
Fluid's adopted tokens and components; resolve conflicts explicitly.

At the start of applicable web-facing UI work, check whether the Annotations
Extensibility skill/plugin is available to the agent and inspect the intended
browser's host capabilities alongside WebMCP. Invoke the skill only when
explicitly selected or permitted by its native invocation policy. Otherwise,
consult the [official guidance](https://learn.chatgpt.com/docs/annotations-extensibility)
and, when project/task instructions authorize it, read the available skill source
as manual guidance; follow [Skill discovery](skills.md). Choose only concrete
feedback hooks (targets, context, or reversible previews) and useful structured
actions before implementation. Feature-detect APIs and verify behavior in the
actual host. If guidance or a capability is unavailable, continue with ordinary
UI and record the fallback and host-evidence gap. See the
[early capability check](design/verification.md#early-capability-check).

During new web-project setup, follow [Design setup](design/setup.md). This base
remains stack-neutral: it does not install application components, host a registry,
or configure a user's global tools. New compatible React apps without an existing
component system must use Fluid as the foundational component/interaction system,
installed selectively. Record a concrete compatibility blocker or explicit user
exception rather than silently skipping it. Established apps and
other stacks keep their chosen system. Figma, MagicPath, generated references, and
UI/UX Pro Max are options, not prerequisites for implementation.

| Task | Guidance |
| --- | --- |
| First UI setup, runtime readiness, or Cloud portability | [Design setup](design/setup.md) |
| Fluid components, registry setup, custom motion, or measured interaction review | [Fluid Functionalism](design/fluid.md): required for adopted Fluid UI work; use the unchanged bundled skill under the [invocation policy](design/fluid.md#project-local-automatic-invocation) |
| Scenario entry points, product/design context, representative screens, external-design handoffs, critique, or hooks | [Workflow](design/workflow.md) |
| Optional exploration of an unsettled direction | [UI/UX Pro Max](design/ui-ux-pro-max.md) |
| Unsettled or material stack choices | [Stack selection and approval](stacks.md#add-the-stack-the-project-needs) |
| UI icon selection and use | [UI icon policy](design/resources.md#ui-icons) |
| Skill responsibilities, component choices, or overlapping guidance | [Resource routing](design/resources.md) |
| Local website inspection, screenshots, visual iteration, accessibility, or host integrations | [Verification](design/verification.md) |
| Native invocation, availability, or manual-guidance fallback | [Skill discovery](skills.md) |
