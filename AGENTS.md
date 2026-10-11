# Working in this repository

Use repository mise tasks and preserve unrelated edits. Carry authorized work
through relevant validation; report results and limitations.

These instructions apply to ChatGPT, local Codex, and Codex Cloud. Inspect the
available checkout, shell, GitHub tools, and permissions; follow
[Environment routes](docs/environments.md#choose-tools-by-capability).
Use direct tools when sufficient. Do not start another execution task solely to
read files or perform supported GitHub operations.

- Keep secrets and real secret references out of commits, logs, and chat.
- Use applicable skills from session, repository, or global scopes when they
  materially improve the task. Load only their relevant guidance; do not load a
  skill solely to satisfy a process step. Preserve explicit-selection rules.
  During setup or for a concrete capability gap, follow
  [Skill discovery](docs/skills.md) and record durable routes.
- For local website inspection, screenshots, and visual iteration, prefer the
  project-local [Agent Browser skill](.agents/skills/agent-browser/SKILL.md).
  For WebMCP, load `agent-browser skills get webmcp-gen` and follow
  [website verification](docs/design/verification.md).
- For new projects, follow [New project recipe](docs/new-project.md) or
  [Local setup](docs/local-projects.md) through mechanical initialization, then
  [Project adaptation](docs/project-adaptation.md): tailor UI design guidance or
  remove it for established non-UI projects. Update affected guidance and checks
  when the stack, architecture, or workflow changes.
- Use or reuse an issue for repository work; use tracked Markdown when GitHub is
  unavailable. Read the issue workflow before starting or updating work.
- Hosted work uses PRs; stack layers target their parent, other PRs target `main`.
  Commit coherent work frequently and push useful checkpoints within scope.
  KETA reviews current-head evidence and blockers, then asks for specific user
  merge approval. The Git workflow defines authority and exceptions; scoped repository rules and user directions apply.
- Run affected checks. Use `mise run ci` for setup, task, or validation changes;
  use `mise run security` for workflow or security changes.

Select matching task routes from [the machine-readable agent map](docs/agent-map.json).
Read entries in order: entries without `when` are required for a matching route;
read conditional entries only when their stated condition applies. Cross-route
references follow the same rule. Select all relevant routes, including `motion`
for every motion task. Do not load every linked document by default.
The map is navigation, not permission or native skill activation; canonical
instructions remain in the linked documents and instruction precedence is unchanged.
See [map format and adaptation](docs/agent-map.md).

## Local-first checks and merge review

The coding executor runs applicable repository mise checks in its own environment
(local or cloud); Muse covers execution or coverage gaps. Follow
[executor-owned validation](docs/environments.md#executor-owned-validation) for
exact-revision evidence and passed/failed/skipped/unavailable/intentionally
inapplicable reports. Local CI PASS is not security clearance or merge eligibility.
KETA reviews current-head evidence and blockers, then asks for specific user
merge approval under [the Git workflow](docs/git-workflow.md#keta-merge-approval).
