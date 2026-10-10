# Emil skills: opt-in project guidance

Use [Emil Kowalski's skills](https://github.com/emilkowalski/skills) for a concrete
design-engineering or motion gap. They are optional, design-only guidance, not a
baseline install or an automatic review of every task. Preserve Impeccable's
broader UX role and adopted Fluid components/tokens; do not add a competing
motion system or reopen settled product decisions. Follow [resource routing](resources.md).

## Select one job

Use the current upstream names, not older aliases. Read the selected `SKILL.md`
and only its needed references before use; the following is a shortlist, not an
instruction to install all of them.

| Native Codex selector | Task and boundary |
| --- | --- |
| `$emil-design-eng` | Focused interface craft/polish; give a concrete task rather than a bare invocation. |
| `$animate` | Implement a requested animation; preserve existing libraries, tokens and reduced-motion behavior. |
| `$find-animation-opportunities` | Read-only search for useful motion and deliberate stillness; proposes, never implements. |
| `$review-animations` | Review a motion diff; retain upstream explicit-selection metadata and do not turn findings into unsolicited fixes. |
| `$improve-animations` | Audit and write plans; does not change app source in audit mode. Execution is a separate explicitly requested mode. |
| `$break-ui` | Requested adversarial fixture testing: dev-only data/toggle or prototype route, synthetic data, report and stop before fixes unless requested. Never ship the test toggle. |

Native/mobile/library/prototype skills are conditional on the actual app and
request; inspect upstream rather than installing its entire catalogue.

## Review and install in the opted-in app

Run setup only from the intended app repository root when installation is within
scope. Keep the source checkout outside skill discovery. Review the upstream
license, selected instructions/references and any commands they propose. Review
the pinned installer source/help before executing third-party code and honor
host approvals. Installation is not authorization to run skill commands, alter
an application, install its dependencies or widen access.

The example installs only the read-only opportunity finder from the reviewed
source ref. Choose another reviewed name only for its matching design task.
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
test ! -e .agents/skills/find-animation-opportunities
test ! -L .agents/skills/find-animation-opportunities
npx --yes skills@1.7.0 add "$emil_source_dir/source" --skill find-animation-opportunities --agent codex --yes --copy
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

## Allow project selection and verify discovery

Do not add a blanket `policy.allow_implicit_invocation: false` restriction to
these project installations. Normal project-local discovery and automatic
selection are appropriate in the opted-in design project. Preserve upstream
front matter, metadata and enabled/disabled state rather than overriding each
skill's invocation semantics. In particular, the pinned `review-animations`
skill sets `disable-model-invocation: true`; preserve that upstream front matter.
For Codex, also merge the following into the selected project's
`.agents/skills/review-animations/agents/openai.yaml`, creating the file if absent:

```yaml
policy:
  allow_implicit_invocation: false
```

Use the YAML boolean `false`, not a quoted string. Preserve existing `interface`,
`dependencies` and other policy fields; do not overwrite the whole metadata file.
The upstream front-matter flag alone is not Codex's documented invocation control;
[Codex's metadata policy](https://learn.chatgpt.com/docs/build-skills#optional-metadata)
prevents implicit invocation while permitting explicit `$review-animations` use.
Apply this exception only to that opted-in project installation and verify the
effective metadata after installation or updates. If the provider is read-only
or the host cannot enforce the policy, report the limitation rather than claiming
the explicit-only setup is complete. Do not apply this restriction to the other
Emil skills or change global settings; other skills' existing policies, including
Fluid's, remain unchanged.

This foundation embeds no Emil skill corpus and installs nothing automatically.

Reload the host if needed, confirm the selected skill is discoverable, and allow
normal automatic selection for matching design tasks except for the restricted
`review-animations` skill. An explicit selector also
works for a concrete task, for example:

> $find-animation-opportunities Inspect the settings screen for useful motion;
> report proposals and rejected candidates only, without editing application code.

Project scope keeps these installed skills out of unrelated repositories;
installed names and descriptions may still enter context within this project.
Install only selected skills and keep the optional pack outside discovery until
the project opts in. Do not claim zero context or verified native activation
merely because a file or route exists. If installation or native selection is
unavailable, apply reviewed manual guidance only within the authorized task and
report the unverified capability.

Source review: [Emil skills at e8a175d](https://github.com/emilkowalski/skills/tree/e8a175de22ae1e49370fc144c1f3bb9aeedf988d),
2026-10-10; [skills CLI 1.7.0](https://github.com/vercel-labs/skills/tree/7407f3893ad4dceab546ac002c3ef806e4000c73).
Paths, flags and overwrite behavior were inspected in source; installers and native
host discovery were not executed as part of this template documentation change.
