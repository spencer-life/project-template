# Discover and use skills

Skills provide task-specific instructions and resources. Start with available
metadata from the session, repository `.agents/skills`, user `~/.agents/skills`,
and configured legacy/plugin roots. Do not scan unrelated home directories. Use
metadata and task context to choose only skills that materially improve the
work. Load the full `SKILL.md` and only the supporting references needed for the
current task before following a skill. Prefer a useful skill already available in
the project, session, or machine.

Before CLI/browser fallbacks, inspect connected plugins and MCP capabilities.
Prefer relevant [Vercel plugin](https://vercel.com/plugin) skills and knowledge
when exposed. Use available [Vercel MCP documentation search](https://vercel.com/docs/agent-resources/vercel-mcp/tools)
for Vercel product docs; Skills.sh discovery is a separate capability. Choose
actual exposed tools and schemas. Check access in each session; a ChatGPT
connection does not guarantee Codex Cloud access.

During setup, when stack or task needs materially change, and whenever work
reveals a useful remaining gap, search for a fitting skill. Existing skills may
already cover the need; ecosystem search is for concrete gaps, not a setup ritual.
Invoke `$find-skills` when available; otherwise use the official
[skills CLI](https://github.com/vercel-labs/skills) with an existing compatible
Node runtime, or search
[skills.sh](https://skills.sh/vercel-labs/skills/find-skills) in a browser. CLI
release `1.7.0` requires Node `>=22.20`; do not add Node only for discovery.
Rankings suggest candidates, but fit depends on reviewing source, tools/runtime,
license, and instructions against project needs and user/repository authority.
Use official sources where available. Browser-only: review the source repository's
full `SKILL.md` and needed references at the same reviewed ref.

For occasional use, a one-time prompt or reviewed source may be enough. These
commands are choices, not a required sequence:

```sh
npx --yes skills@1.7.0 find "<focused query>"
npx --yes skills@1.7.0 add owner/repo --list
npx --yes skills@1.7.0 use owner/repo --skill skill-name
npx --yes skills@1.7.0 add owner/repo --skill skill-name --agent codex --yes --copy
```

The `use` command outputs the full `SKILL.md` but only temporary paths and names
for its references; do not pass `--agent`, which launches another CLI. Supply
needed reference contents when using that prompt elsewhere. For repeated team
use, prefer a reviewed project-scoped install. Run it from the intended repository
root and inspect installed paths and scope before committing. It creates
`skills-lock.json` with source, source type, skill path, and computed hash; this
does not pin an immutable upstream commit. Track the full skill/resources and
lock file for Cloud clones. For every durable selected skill, including one
available globally, add a short route to relevant `AGENTS.md`: trigger,
skill/source, invocation/fallback. Record the reviewed upstream source and its
immutable ref where available; include required license and attribution when
tracking third-party content. Review installed content before use. Do not copy
skill bodies, personal absolute paths, or long catalogues into guidance.

Preserve each skill's enabled/disabled state and invocation settings; respect its
trigger, scope, and any user disablement. Use the host's supported explicit
selector for native explicit-only selection: `$skill-name` in Codex task or
delegation inputs, or ChatGPT's `@` skill selector when available. An `AGENTS.md`
mention alone is not native activation. When task or project instructions authorize
selected-skill guidance but native invocation is unavailable, read and apply the
full skill and needed references as manual guidance. Project-local Fluid and selected Emil copies have the user-authorized
implicit-invocation policy described in [Fluid](design/fluid.md),
[Emil](design/emil-skills.md), and the project-local
[Agent Browser skill](../.agents/skills/agent-browser/SKILL.md). For Agent Browser,
implicit use is limited to local website inspection, screenshots, visual
iteration, and WebMCP work; actions with external or lasting effects still need
the user's authorization. Follow the scoped Fluid and Emil instructions,
including relevant Emil guidance for every motion task. Preserve global settings
and unrelated explicit-only skills. The bundled [TypeUI Fundamentals](../.agents/skills/typeui-fundamentals/SKILL.md)
adds a project-local implicit-invocation exception for concrete design-principle
gaps, not a default review for every UI task; follow
[resource routing](design/resources.md). Outside those scoped policies, do not
bypass explicit selection requirements or change flags. Never claim native activation
from an index or infer tools or authority. Otherwise use official documentation
or hand off missing access or tools. The CLI's Codex global target (`~/.codex/skills`) may differ from
`~/.agents/skills`; its listing alone is incomplete.
A selector such as `owner/repo@skill-name` names a skill, not a pinned version.

For substantive JavaScript or TypeScript work with installed dependencies, also
follow [Intent guidance](stacks.md#dependency-guidance-and-tanstack). Intent
discovers dependency-provided, versioned guidance and complements project skill
discovery.

References: [skills CLI](https://github.com/vercel-labs/skills),
[find-skills](https://skills.sh/vercel-labs/skills/find-skills), and
[ChatGPT skills](https://learn.chatgpt.com/docs/build-skills).

For skill format questions, use the official [Agent Skills documentation index](https://agentskills.io/llms.txt).

## Inspect copied guidance and invocation

Prerequisites: identify the selected skill/source from durable project guidance
and its project-local `SKILL.md`; use existing access and a compatible installed
runtime. The canonical installation commands are above and in design setup;
inspect source before an authorized update, never run an unfiltered updater.
For GitHub sources, set `SKILL_UPSTREAM`, `UPSTREAM_BRANCH` and `REVIEWED_REF`
from the actual recorded source/default branch/ref, then perform these reads:

```sh
gh api "repos/$SKILL_UPSTREAM" --jq '{default_branch: .default_branch, url: .html_url}'
gh api "repos/$SKILL_UPSTREAM/commits/$UPSTREAM_BRANCH" --jq .sha
# Set CANDIDATE_REF to the full SHA returned by the inspected upstream.
gh api "repos/$SKILL_UPSTREAM/compare/$REVIEWED_REF...$CANDIDATE_REF" --jq '{status: .status, files: [.files[].filename]}'
```

Expect exit `0` with the real branch, full SHA and changed-file list. Nonzero
means failed/incomplete source verification; preserve working copies and resolve
access or use reviewed upstream files through an available connector/browser.
No-release repositories still need commit/source review; a skills-lock content
hash is not a reviewed immutable upstream ref. Read the selected changed skill,
references and license at the candidate ref; compare against local customizations.
These commands do not install anything or establish compatible instructions.

Set `SKILL_DIR` to the actual selected project-local directory. Inspect paths
before reads/writes; do not follow project symlinks into a global provider:

```sh
set -eu
mise exec -- python - "$SKILL_DIR" <<'PY'
from pathlib import Path
import sys
root = Path.cwd().resolve()
skill = Path(sys.argv[1])
for path in (skill, skill / "SKILL.md", skill / "agents/openai.yaml"):
    if not path.resolve().is_relative_to(root):
        raise SystemExit("skill path escapes project")
print("project-local path:", skill.resolve())
if not (skill / "SKILL.md").is_file():
    raise SystemExit("missing SKILL.md; installation not verified")
PY
rg -n 'allow_implicit_invocation|disable-model-invocation' "$SKILL_DIR/agents/openai.yaml" "$SKILL_DIR/SKILL.md"
git diff -- "$SKILL_DIR" skills-lock.json
```

Path inspection exits `0` for an existing local skill body or nonzero for a
missing/escaping path. `rg` exits `1` for no matching metadata and `2` for unreadable
files; neither establishes readiness. Inspect the full YAML/front matter with the
file tools: Fluid and selected Emil copies require the boolean `true` under
`policy.allow_implicit_invocation`; the selected Emil review exception also needs
its documented project-local front-matter change. Preserve global state and
unrelated explicit-only restrictions. A text match does not validate YAML semantics
or host activation. Verify discovery in the actual host, explicitly select a
matching authorized task when supported, and record what it loaded. For every
motion task, read and apply relevant Emil guidance even if automatic selection
misses it. If native invocation is absent, record the manual-guidance fallback.
