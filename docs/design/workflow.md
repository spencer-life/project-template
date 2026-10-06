# Design context, Impeccable, and Figma

Use [the design router](../design.md) to select the relevant work. Reuse one
enabled Impeccable provider and its actual skill directory; a global skill and a
plugin can ship different versions. Load that provider's full `SKILL.md` and
only the applicable playbook. Preserve its invocation policy using [skill discovery](../skills.md).
A route in this repository is guidance, not proof of native activation or access.

## Establish and preserve context

Inspect the target surface, product truth, incumbent implementation, design
files, and relevant screenshots before choosing preserve, extend, or redesign.
Refinements preserve identity and behavior; redesigns preserve product facts and
constraints while establishing a replacement direction. Missing `DESIGN.md`
alone does not mean the project has no established design.

For new UI repositories, follow [UI/UX Pro Max setup and exploration](ui-ux-pro-max.md)
before implementation. For an unsettled visual direction, use the skill's searches
to compare relevant options against user goals and existing context, then carry
the selected direction into Impeccable and editable Figma work. Keep established
design decisions when the request calls for refinement.

For providers supporting it, run their documented context loader once per
session from the project root, using the selected skill's base directory and a
focused target. If execution is unavailable, read existing context directly and
report loader, detector, and hook verification as unavailable. Follow the loaded
version's stale-context instructions; diagnosis does not authorize unrelated
repairs. Read its craft guidance immediately before UI edits.

| Record | Ownership |
| --- | --- |
| `PRODUCT.md` | Confirmed goals, users, platform, stack, constraints, and decisions |
| `DESIGN.md` or established design documentation | Shared visual rules, actual tokens, components, and references |
| `.impeccable/design.json` | Generated companion metadata; use the selected tool's writer |
| `.impeccable/surfaces/` | Surface-specific purpose and direction when supported |
| Figma file | Editable designs, variants, variables, and meaningful interaction states |

Keep these records consistent rather than maintaining conflicting design
systems. Record the Figma URL/node and component/token mappings in project
context. Track durable facts and supported shared configuration; keep local
consent, caches, credentials, and host trust out of shared design records.
[Impeccable context](https://impeccable.style/docs/context/).

Impeccable's current document workflow follows the [Google Labs DESIGN.md format](https://github.com/google-labs-code/design.md).
That format is evolving; retain established project conventions and use the
selected provider's compatible schema. When adopting it, pin the reviewed
`@google/design.md` linter with the project's package manager and expose its real
lint command through mise. The upstream example is
`npx @google/design.md lint DESIGN.md`; adapt execution to [the project's dependency owner](../stacks.md).
It validates the document/schema and supported token/contrast checks, not the
rendered application. Keep optional tool-specific details in their supported
companions, not competing token definitions.

## Choose the relevant Impeccable work

These are agent requests using a supported Codex skill selector, not shell
commands. Use the actual exposed selector if the provider is namespaced. Other
hosts follow [skill discovery](../skills.md) for native or manual guidance.

| Request | When it fits |
| --- | --- |
| `$impeccable init` | Capture missing or materially changed product context; it does not choose a visual system |
| `$impeccable shape` or new-work playbook | Establish a new surface or redesign direction |
| `$impeccable document` | Capture an existing design system from actual code |
| `$impeccable extract` | Consolidate reusable tokens/components when needed |
| `$impeccable live` / supported variant commands | Iterate alternatives in a runnable browser with the provider's overlay support |
| `$impeccable critique` / `$impeccable audit` | UX/visual review or technical quality review, respectively |
| Targeted fix/refinement, then `$impeccable polish` | Resolve actual findings and finish within scope |
| `$impeccable doctor` | Requested setup/drift diagnosis; may perform documented mechanical repairs |

Select stages for the task; a small refinement can proceed from incumbent
context without a full workshop. Use realistic content, appropriate assets, and
one representative screen/flow before broad expansion. Impeccable Live requires
its documented runtime/browser support; a runnable page alone does not establish
an active overlay. Ordinary browser inspection is the fallback.
[Current playbooks](https://github.com/pbakaus/impeccable), [doctor](https://impeccable.style/docs/doctor/).

## Editable Figma before substantial implementation

For substantial new UI or redesigns, default to developing the editable design
in Figma before implementation when tools and file access support it. Reuse the
existing file/library and conventions; organize native frames, components,
variants, styles/variables, and relevant responsive/interaction states so the
user can revisit the design. For small changes, use the existing design and
update only meaningful affected records.

A generated image can help establish direction or serve as a reference layer;
it is not editable UI. Use native Figma creation/editing tools for editable
structure. Capture-to-design operations have client/platform limitations and
should not be assumed to create a new design from scratch. Inspect actual
schemas, access, and available skills before choosing a tool.

Load the applicable Figma skills: new-file creation, composed-design creation,
`figma-use` before native writes, and design-to-code before fetching implementation
context. Use design-system/library queries and Code Connect when mappings
materially improve reuse. Adapt generated examples to the approved framework,
real project components, and existing tokens; verify the result in the app.
Keep meaningful code, Figma, and documented decisions reconciled. If editable
writes are unavailable, record the limitation and prepare a reviewable design or
handoff without claiming the Figma record is complete.
[Figma tools and prompts](https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/).

## Enable applicable automatic checks

During applicable project setup, invoke `$impeccable hooks on`, then
`$impeccable hooks status` using the selected provider's hook playbook. Review
its project changes and dependencies. Host support, executable scripts, plugin
enablement, and hook trust are separate prerequisites: installing a plugin or
writing hook configuration does not prove execution. Codex skips untrusted
non-managed plugin hooks until the user reviews/trusts the current definition.
Where required, prepare the concrete definition for the user's host trust step
in Settings → Hooks or `/hooks`; never bypass it.
[Impeccable hooks](https://impeccable.style/docs/hooks/), [OpenAI hook support](https://developers.openai.com/plugins/build/plugins).

Verify relevant detector execution after an actual applicable UI edit and
inspect its result; silence is inconclusive. Record configured versus observed
checks separately. Use supported manual scans and normal validation if the host
cannot execute hooks. Keep detectors focused on affected UI, avoid duplicate
hook installations, and add CI checks only for a real project need. Follow the
provider's bounded review policy while resolving required findings and gates.

## Workflow overview

![Flowchart showing how context, unresolved choices, scope, Figma access, implementation, and review shape the design workflow.](flowchart.svg)

[Open the editable HTML source](flowchart.html).
