# Design and UI work

Use this route for interface design, UX, visual changes, components, accessibility,
and motion. Impeccable is the default workflow for applicable UI work; select
relevant stages for the task and honor project decisions and explicit direction.
Start by inspecting the brief, running product, platform, repository, and current
visual/design sources. Do not invent a product or replace a working identity during
refinement. For a new project, record verified product facts in PRODUCT.md when
that convention fits, and keep shared visual decisions in DESIGN.md or the
project's established source. Treat generated context as a starting point to
reconcile, not a second conflicting authority.

For substantial new designs or redesigns, use available Figma tools to create an
organized, editable design before implementation. Build native frames and relevant
components, variants, styles, variables, responsive and interaction states; an
image placed in Figma remains a reference image. Small refinements can proceed
from the existing implementation and design record. Mockup-first is appropriate
when a visual direction is unresolved: use image generation if available and
useful, then translate the chosen direction into editable Figma UI. Build-direct
remains available for clear briefs, constrained tools, or explicit user direction.

Follow [stack guidance](stacks.md#add-the-stack-the-project-needs) for
unsettled choices. Work from a representative screen or flow, using real content and relevant states;
then address responsive behavior, keyboard use, semantics, accessibility, and
reduced motion before expanding. Verify the actual experience, fix observed issues,
and reconcile meaningful design changes with Figma and project context. See
[project-specific workflow](design/workflow.md) and [verification](design/verification.md)
for task stages and evidence, and [resource routing](design/resources.md) for
conditional tools, skills, and stack references.

Use only enabled skills and tools that are actually available in the session.
Consult [skill discovery](skills.md) for native invocation, explicit selection,
and fallbacks; a route in this document does not activate a skill or guarantee
host access. Impeccable commands, hooks, and checks belong to its current skill
and repository instructions: initialize and diagnose only when applicable, and
confirm that configured hooks are trusted and actually run before relying on them.

![Flowchart showing how context, unresolved choices, scope, Figma access, implementation, and review shape the design workflow.](design/flowchart.svg)

[Open the HTML source](design/flowchart.html).

Use Impeccable where applicable. Review context; wait for user decision on unresolved substantial stack choices. Small refinements follow incumbent context. Substantial work keeps direction in context; mock up when useful. Create editable Figma first with write access; otherwise document the fallback. Implement a representative flow; verify states, responsiveness, keyboard access, semantics, accessibility, and reduced motion; fix findings and reconcile context.
