# Verify the experience and website integrations

Use this reference for browser review, accessibility, performance, or applicable
website integrations. Choose checks for the affected surface and risk; follow
[the design workflow](workflow.md) for context and [resource routing](resources.md)
for supporting guidance.

## Choose available browser capabilities

Inspect actual tool schemas, installed CLI help/version, host access, and relevant
skills before selecting a path. Reuse available installations and browser assets;
a configured MCP or plugin does not establish authentication or working access.

| Tool | Responsibility and limits |
| --- | --- |
| [Agent Browser](https://github.com/vercel-labs/agent-browser) | Preferred for local website inspection, screenshots, and visual iteration; also supports headless interaction, debugging, and supported WebMCP commands. Load the project skill for version-matched instructions. |
| [Playwright CLI](https://github.com/microsoft/playwright-cli) | Interactive browser exploration and reproducible flows using its actual CLI skill/help. Use [Playwright best practices](https://playwright.dev/docs/best-practices) for maintained tests; a CLI exploration is not a committed regression test. |
| [Goal-driven e2e](e2e.md) | Optional maintained behavioral tests for meaningful web or mobile journeys; complements visual and accessibility review. Preserve the incumbent test framework for ordinary deterministic coverage. |
| [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Console/network inspection, responsive emulation, supported audits, and performance traces. Inspect the tool's categories: the reviewed Lighthouse tool excludes performance, which uses tracing separately. |
| Available native browser | Visual/manual review and host-specific integrations. Use the actual browser interface; an ordinary Chrome session cannot establish ChatGPT annotation support. |

Accessibility snapshots describe structure, not an accessibility audit. Automated
checks detect some problems; verify real keyboard/focus behavior and relevant
assistive-technology interactions too. See [Playwright accessibility testing](https://playwright.dev/docs/accessibility-testing).

## Evidence before completion

Review the representative flow and affected states against the intended design:
real controls and completion, loading/empty/error/success states, relevant widths,
keyboard navigation and focus, semantics, contrast, reduced motion, console errors,
and failed requests. Include an explicit accessibility review. Record motion when
timing matters; measure performance when the change introduces a plausible risk.
Fix observed issues and recheck affected behavior rather than repeating every
unchanged audit. Report exactly what ran, its target, findings, and limitations.

For shadcn projects, load the matching skill and inspect the available
[CLI help](https://ui.shadcn.com/docs/cli) early. Use the established project runner
when no standalone executable resolves; inspect components and preview changes
before applying them. Its MCP audit checklist supplies imports, dependency, lint,
and TypeScript review prompts; it does not execute checks. Run the project's
actual lint/type/test commands through mise, without adding duplicate enforcement.

Independent technical and visual reviewers are useful for substantial UI work
when they provide distinct evidence. Assign separate browser sessions and test
data; share the development server unless state interference requires isolated
instances. Combine findings and verify fixes. If delegation or a browser is
unavailable, review directly within available capabilities and report the gap.

Keep local iteration focused and reuse dependency/browser caches. Add browser CI
only for meaningful repeatable coverage; reuse existing jobs and checks, limit
expensive work to affected behavior, and retain required-check completion. Follow
[Actions efficiency and safeguard guidance](../template-maintenance.md#review-actions-changes)
before changing triggers, caching, or job topology.

## Early capability check

Before implementation on a web-facing surface, check whether the agent can use
Annotations Extensibility guidance and inspect the intended host's support
alongside WebMCP. Invoke the skill only when explicitly selected or allowed by
its native invocation policy. Otherwise, consult the
[official guidance](https://learn.chatgpt.com/docs/annotations-extensibility)
and, when project/task instructions authorize it, read the available skill
source as manual guidance; see [Skill discovery](../skills.md). The skill guides
implementation but does not install or instrument a site. Choose only hooks that
solve a concrete feedback or workflow need; do not add advanced hooks to every
page. If guidance or host capability is unavailable, continue with ordinary UI,
follow the documented fallback, and record the host-verification gap. Source
inspection and ordinary rendering do not prove host support.

## Annotations: feedback context

Use Annotations Extensibility when selection, context, or a reversible preview
would improve feedback; default browser annotations may already be enough. Add
only useful selection targets and small context that is not already visible or
inferable. Never put secrets or behavioral instructions in metadata. Annotation
feedback does not automate application actions or grant permission to perform
them.

Feature-detect the needed `document.oai.annotation` methods in the actual secure,
top-level host. Keep `request()` and `toggle()` within direct user activation;
the browser and user control annotation editing and submission. Keep previews
reversible and separate from persistent app state, preserve ordinary drafts and
Save behavior, and ensure cleanup restores ordinary rendering and releases owned
resources. Verify target selection, supplied context, preview reset, and normal
interaction in the supporting browser. If unavailable, test the fallback and
report native verification as outstanding; screenshots or source inspection do
not prove it.

## WebMCP: application actions

For websites with useful agent actions, consult [current WebMCP guidance](https://learn.chatgpt.com/docs/webmcp)
and the [imperative API](https://developer.chrome.com/docs/ai/webmcp/imperative-api)
early in implementation. Load the version-matched Agent Browser workflows with
`agent-browser skills get core --full` and WebMCP guidance with
`agent-browser skills get webmcp-gen`. See the official [Agent Browser skills](https://agent-browser.dev/skills)
and [WebMCP](https://agent-browser.dev/webmcp) guides.

Feature-detect `document.modelContext.registerTool`. For websites we build, expose
useful first-party tools that reuse actual UI actions, validation, authorization,
confirmations, and state; keep inputs/outputs narrow and synchronize results with
visible UI. Keep this structured action surface separate from annotation
feedback. Expose only narrow, task-relevant, non-sensitive inputs and results;
never expose secrets. Preserve existing authorization, validation, and confirmation
requirements. Do not add dummy tools or bypass security boundaries. Tool
annotations describe behavior and do not grant authority. WebMCP is experimental:
preserve ordinary operation in unsupported browsers and clean up registrations
when needed. Follow the [current specification](https://webmachinelearning.github.io/webmcp/)
and actual host support; ChatGPT currently supports top-level imperative tools,
not declarative form registrations or iframe tools.

Verify real discovery/invocation, failures, permission boundaries, and UI state
in a supported host. Unit or source checks cannot establish native discovery.
This is website tooling, separate from annotation feedback and a server-side MCP
service; add adapters or evaluation frameworks only for an actual product need.

## Concrete browser inspection

Prerequisites: an already selected/available Agent Browser installation with its
reviewed skill, a running authorized app URL, suitable synthetic test data, and
its required browser assets. Inspect `agent-browser --help` first; if it is absent
or this version lacks a command, use the available native browser/connector schema
or the incumbent Playwright test task rather than installing another test owner.
For the supported CLI operations:

```sh
mkdir -p .repo-state
agent-browser open "$APP_URL"
agent-browser snapshot -i
agent-browser screenshot .repo-state/ui-review.png
agent-browser close
```

Exit `0` must show the requested page, interactive element references and a saved
image; inspect those artifacts, console/network evidence and real controls. On
failure inspect the target/server/browser availability and retry only after fixing
the cause. Use a separately owned session when other browser work is active,
following this version's session options. These reads/owned browser-session actions
are not application changes or permission to submit forms. A screenshot/snapshot
does not prove keyboard access, accessibility, performance or reduced-motion
behavior; the manual review above and actual app regression checks remain required.
The neutral template has no app server or browser test task, so those integrations
remain unavailable until a generated project adopts and verifies them.
