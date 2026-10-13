# Emil skills: required motion guidance

For any animation or motion work, always load and apply the relevant
[Emil Kowalski skills](https://github.com/emilkowalski/skills): planning,
implementation, refinement, debugging, and review, including CSS-only motion and
work within Fluid. This is required guidance, not an optional gap-filler.
Install the needed skills only in the project. Do not install the whole catalogue
or modify global skill settings.

Preserve Impeccable's broader UX role and adopted Fluid components/tokens.
Use Emil's guidance to inform the motion work without adding a competing system
or independently retiming Fluid components. Explain concrete conflicts and
resolve them against accessibility, product requirements, and the adopted system;
do not silently skip either source. Follow [resource routing](resources.md).

## Select one job

Use the current upstream names, not older aliases. Read the selected `SKILL.md`
and only its needed references before use. The following catalogue routes jobs;
it is not an instruction to install or invoke all of them. Give each selector a
concrete target and requested outcome; several bare invocations only announce
readiness.

| Native Codex selector | Task and boundary |
| --- | --- |
| `$emil-design-eng` | Focused interface craft/polish; give a concrete task rather than a bare invocation. |
| `$prototype` | Explore a few genuinely different UI variants when direction is unsettled; keep exploration isolated and promote only the selected variant. |
| `$animate` | Plan/implement a particular web animation after deciding whether motion is useful; preserve libraries, tokens and reduced motion. |
| `$animate-expo` | React Native/Expo animation and gesture implementation; use the actual native dependencies and thread model. |
| `$mobile-native` | Address web-on-phone interaction polish when the actual mobile surface needs it. |
| `$apple-design` | Apple's physical interaction principles translated for the web; useful for gestures/sheets, not proof of native implementation. |
| `$find-animation-opportunities` | Read-only search for useful motion and deliberate stillness; proposes, never implements. |
| `$review-animations` | Review motion changes; project-local automatic invocation is enabled, but findings do not authorize unsolicited fixes. |
| `$improve-animations quick <target>`, `$improve-animations deep <target>`, or a category such as `$improve-animations performance <target>` | Audit application source; may write plans, but no app edits, installs, builds, formatters, or commits in audit mode. |
| `$improve-animations plan <description>` or `$improve-animations reconcile` | Create or reconcile plans against current source; plan files may change. |
| `$improve-animations execute <plan>` | Explicit execution mode: isolated worktree executor, then motion diff review. Requires applicable task authority and supported executor/Git capabilities. |
| `$break-ui` | Requested adversarial fixture testing: dev-only data/toggle or prototype route, synthetic data, report and stop before fixes unless requested. Never ship the test toggle. |
| `$animation-performance` | Diagnose web frame-budget causes and report evidence; apply corrections when authorized. Measure rather than infer smoothness from a fast laptop. |
| `$animation-vocabulary` | Identify the exact motion term from an informal description; a lookup, not an implementation phase. |
| `$ask-sonner` | Sonner-specific toast behavior and API guidance when the app already uses or deliberately selects it. |
| `$write-swift` | Swift language/concurrency/implementation guidance for a real Swift target; not a generic visual audit. |
| `$pick-ui-library` | Resolve a genuinely open library choice; do not reopen the required new-compatible-React Fluid choice or migrate an established system. |

For web/PWA motion, use `$animate`; add `$mobile-native` for actual web-on-phone
issues. For React Native/Expo, use `$animate-expo`. For Swift, use `$write-swift`
for engineering and the project's native platform guidance for UI/motion; apply
fitting Emil purpose/restraint/review principles without importing web libraries
or CSS recipes. `$apple-design` is a web translation, not a Swift implementation
skill. Label browser, simulator, and device evidence separately in
[verification](verification.md#match-the-actual-platform).

Do not confuse `$animate` with `$impeccable animate <target>`. They are distinct
owners and contracts. In Fluid, preserve its interaction system while applying
the relevant Emil guidance. Merge duplicate findings before any corrections.
Audit-only requests stop at their report; authorized implementation continues in
a separate correction phase. If the user prohibits all file writes, a skill that
creates plans or fixtures needs a scoped observational alternative, accurately
labelled rather than reported as a completed full command.

## Reusable motion examples

Use the [Animation Playground](https://animation-playground-murex.vercel.app/)
as an example library alongside Emil's decision principles. Search its
[catalog](https://animation-playground-murex.vercel.app/catalog.json) by stable
recipe ID, then read the full recipe, including its use/avoid guidance, timing,
reduced-motion behavior, dependencies, and source links. Adapt only the needed
behavior to the project's stack, tokens, and interaction system; preserve
semantics, keyboard and touch use, and interrupted or repeated flows. Keep
applicable license notices, add no dependency without a concrete need, and
record the recipe ID and source link with the change. A palette query is a
preview choice, not a required theme. Verify the integrated behavior with the
applicable accessibility/axe checks and, when in scope, break-ui; report only
checks actually completed.

## Review and install in the project

Run setup only from the intended app repository root when installation is within
scope. Keep the source checkout outside skill discovery. Review the upstream
license, selected instructions/references and any commands they propose. Review
the pinned installer source/help before executing third-party code and honor
host approvals. Installation is not authorization to run skill commands, alter
an application, install its dependencies or widen access.

The example installs animation implementation and review guidance from the
reviewed source ref. Add other reviewed names only for their matching tasks.
It uses the existing compatible Node runtime and [skills CLI](../skills.md);
do not add Node to the neutral template or run these commands each session.

```sh
set -eu
emil_source_dir="$(mktemp -d)"
emil_ref=2d228630ba1446365f614a108cb8252f1feda202
git clone https://github.com/emilkowalski/skills.git "$emil_source_dir/source"
git -C "$emil_source_dir/source" checkout --detach "$emil_ref"
test "$(git -C "$emil_source_dir/source" rev-parse HEAD)" = "$emil_ref"

# Discovery only: inspect names and source before installing.
npx --yes skills@1.7.0 add "$emil_source_dir/source" --list

# Refuse symlinked discovery parents and an existing target.
test ! -L .agents
test ! -L .agents/skills
for skill in animate review-animations; do
  test ! -e ".agents/skills/$skill"
  test ! -L ".agents/skills/$skill"
done
for skill in animate review-animations; do
  npx --yes skills@1.7.0 add "$emil_source_dir/source" --skill "$skill" --agent codex --yes --copy
done
```

Run the guarded install as a sequence that stops on any failed command. Do not
use `--global`/`-g`, `--all`, an unfiltered install or another provider target.
Inspect the destination's parents for symlinks before installation; they must
resolve inside the app checkout. For an existing customized, disabled or plugin
provider, reuse it or review an update separately instead of overwriting it.

Codex's supported project path is `.agents/skills/<name>/SKILL.md`; sibling
references/resources stay in that selected directory. Copy the reviewed upstream
MIT `LICENSE` to `.agents/skills/<name>/LICENSE` if absent. Track the selected files,
license and project `skills-lock.json` for Cloud clones. A local-source lock entry
can contain the temporary checkout path: record the official source and full ref
in the app's durable guidance as well; neither that path nor a selector pins an
upstream revision. The committed files are the portable installation.

## Enable project-local automatic invocation

For each selected Emil skill installed inside this project's
`.agents/skills/<name>`, merge the following into `agents/openai.yaml`,
creating the file if absent:

```yaml
policy:
  allow_implicit_invocation: true
```

Use the YAML boolean `true`. Preserve `interface`, `dependencies`, and
unrelated policy fields. This user-authorized project policy overrides the
earlier explicit-only exception for `review-animations`. Its reviewed upstream
front matter contains `disable-model-invocation: true`; set that flag to
`false` in the project-local copy as well so the selection instructions do not
contradict one another. Record this small metadata customization and reapply it
deliberately after upstream updates; preserve the skill body and operational
boundaries. Never edit a global copy or follow a project symlink into one.

Check actual install paths, skill discovery, and effective metadata after setup
or updates. Automatic selection is permitted, not guaranteed. The mandatory
motion route requires reading and applying the matching skill even if native
selection misses it; explicit selectors remain available. If installation or
native selection is unavailable, apply the reviewed skill and references
manually within the authorized task and report the unverified capability.
Do not claim native activation merely because a file or route exists.

Selection does not authorize unrelated actions: opportunity discovery remains
read-only, audit mode remains an audit, and fixes need the task's authority.
Use only the skills relevant to the work; mandatory motion guidance does not
mean running every script or every review on every edit. Non-motion engineering
does not trigger these skills. Broader design craft uses the matching skill
when applicable.

This neutral template provides the setup policy and routes, without installing
an application or executing skill commands. Generated projects track the selected
skill files and metadata so cloud clones receive the same guidance.
[Codex metadata reference](https://learn.chatgpt.com/docs/build-skills#optional-metadata).

Source review: [Emil skills at 2d22863](https://github.com/emilkowalski/skills/tree/2d228630ba1446365f614a108cb8252f1feda202),
2026-10-13. The [diff from the prior e8a175d review](https://github.com/emilkowalski/skills/compare/e8a175de22ae1e49370fc144c1f3bb9aeedf988d...2d228630ba1446365f614a108cb8252f1feda202)
adds the performance skill and its README entry; it does not change the selected
`animate`/`review-animations` installation example. Installer reference:
[skills CLI 1.7.0](https://github.com/vercel-labs/skills/tree/7407f3893ad4dceab546ac002c3ef806e4000c73).
Paths, flags and overwrite behavior were inspected in source; installers and native
host discovery were not executed as part of this template documentation change.

For a motion task, use the concrete [copied-source and invocation checks](../skills.md#inspect-copied-guidance-and-invocation)
before setup/update claims and the [browser recipe](verification.md#concrete-browser-inspection)
for observed behavior. The installation recipe above stops on failed path/ref or
installer checks. Successful copying verifies local files only; record source ref,
metadata, host discovery and reduced-motion/interaction evidence separately.
Use the relevant selector from the job table in the authorized Codex task (for
example `$animate` plus the specific requested animation), or read the selected
`SKILL.md` and needed references through actual file tools as the documented
fallback. Native selection is not a shell command or additional action authority.
