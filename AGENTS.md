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

Read supporting guidance when the task needs it, before the relevant operation:

| Task | Guidance |
| --- | --- |
| Setup, unfamiliar environment, or missing tools/access | [Environments](docs/environments.md) |
| Work tracking or issue editing | [Issue workflow](docs/issues.md) |
| Branches, stacked PRs, delivery, cleanup, or dependency maintenance | [Git workflow](docs/git-workflow.md) |
| Bootstrap dependency freshness or ongoing version review | [Dependency freshness](docs/dependency-freshness.md) |
| JS/TS dependencies or implementation; application stack selection | [Stacks: aube and Intent](docs/stacks.md) |
| UI/UX, visual design, components, accessibility, or motion | [Design workflow](docs/design.md) |
| Any animation or motion work | [Emil skills](docs/design/emil-skills.md): required relevant guidance, project-local automatic invocation; preserve the adopted interaction system |
| New UI project, design-tool setup, or missing design skills | [Design setup](docs/design/setup.md): select the applicable upstream skills; configure Fluid only in a compatible app |
| Credentials or secret-dependent commands | [Secrets: Proton Pass](docs/secrets.md) |
| Create or initialize a hosted project | [New project recipe](docs/new-project.md) |
| GitHub settings or CI access | [Repository setup](docs/repository-setup.md) |
| Creating a local-only project | [Local setup](docs/local-projects.md) |
| Updating this reusable foundation | [Template maintenance](docs/template-maintenance.md) |
| Preparing a PR | [Contributing](CONTRIBUTING.md) |
| Reviewing a PR's next action | [PR disposition](docs/pr-disposition.md): recommend merge, close, contributor fix or attributed takeover; preserve specific action approval |
| Optional hk/jactionlint or Rust cache trial | [Tooling pilots](docs/tooling-pilot.md): manual check-only opt-in; no automatic hooks or cache changes |

## Local-first checks and merge review

The coding executor runs applicable repository mise checks in its own environment
(local or cloud); Muse covers execution or coverage gaps. Follow
[executor-owned validation](docs/environments.md#executor-owned-validation) for
exact-revision evidence and passed/failed/skipped/unavailable/intentionally
inapplicable reports. Local CI PASS is not security clearance or merge eligibility.
KETA reviews current-head evidence and blockers, then asks for specific user
merge approval under [the Git workflow](docs/git-workflow.md#keta-merge-approval).
