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
and only its needed references before use; the following is a shortlist, not an
instruction to install all of them.

| Native Codex selector | Task and boundary |
| --- | --- |
| `$emil-design-eng` | Focused interface craft/polish; give a concrete task rather than a bare invocation. |
| `$prototype` | Explore a few genuinely different UI variants when direction is unsettled; keep exploration isolated and promote only the selected variant. |
| `$animate` | Implement a requested animation; preserve existing libraries, tokens and reduced-motion behavior. |
| `$mobile-native` | Address web-on-phone interaction polish when the actual mobile surface needs it. |
| `$find-animation-opportunities` | Read-only search for useful motion and deliberate stillness; proposes, never implements. |
| `$review-animations` | Review motion changes; project-local automatic invocation is enabled, but findings do not authorize unsolicited fixes. |
| `$improve-animations` | Audit and write plans; does not change app source in audit mode. Execution is a separate explicitly requested mode. |
| `$break-ui` | Requested adversarial fixture testing: dev-only data/toggle or prototype route, synthetic data, report and stop before fixes unless requested. Never ship the test toggle. |

Native/mobile/library/prototype skills are conditional on the actual app and
request; inspect upstream rather than installing its entire catalogue.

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
emil_ref=e8a175de22ae1e49370fc144c1f3bb9aeedf988d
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

Source review: [Emil skills at e8a175d](https://github.com/emilkowalski/skills/tree/e8a175de22ae1e49370fc144c1f3bb9aeedf988d),
2026-10-10; [skills CLI 1.7.0](https://github.com/vercel-labs/skills/tree/7407f3893ad4dceab546ac002c3ef806e4000c73).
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
