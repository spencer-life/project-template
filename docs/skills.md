# Use the bundled skills

Start with the task, applicable instructions, and this index. The selected upstream
packages are already committed under `.agents/skills/`; do not reinstall them or
read the entire catalogue. Load the chosen **full `SKILL.md`**, then only the
resources it calls for. References and scripts remain in their upstream layout.

## Bundled selectors and entry points

| Codex selector and full skill | Select for |
| --- | --- |
| [`$fluid-functionalism`](../.agents/skills/fluid-functionalism/SKILL.md) | Evaluate or use Fluid components and their interaction rules |
| [`$modern-web-guidance`](../.agents/skills/modern-web-guidance/SKILL.md) | Applicable HTML/CSS/browser feature work; search, then retrieve relevant guidance |
| [`$vercel-react-best-practices`](../.agents/skills/vercel-react-best-practices/SKILL.md) | React performance; apply Next.js/server rules only to matching architectures |
| [`$emil-design-eng`](../.agents/skills/emil-design-eng/SKILL.md) | Build and polish web interactions, feedback and transitions |
| [`$animation-playground`](../.agents/skills/animation-playground/SKILL.md) | Search and verify reusable web animation source through the plugin or public JSON |
| [`$choreograph`](../.agents/skills/choreograph/SKILL.md) | Coordinate multi-element motion and staggered sequences |
| [`$gestures`](../.agents/skills/gestures/SKILL.md) | Drag, swipe, release velocity and interruptible sheets |
| [`$fix-layout-shift`](../.agents/skills/fix-layout-shift/SKILL.md) | Diagnose and fix unexpected layout movement |
| [`$ui-research`](../.agents/skills/ui-research/SKILL.md) | Research UI patterns and compare evidence for a specific question |
| [`$ask-emil`](../.agents/skills/ask-emil/SKILL.md) | Explicit only. Choose a suitable Emil workflow |
| [`$learn-taste`](../.agents/skills/learn-taste/SKILL.md) | Explicit only. Turn design feedback into scoped project guidance |
| [`$apple-design`](../.agents/skills/apple-design/SKILL.md) | Apple-inspired interaction principles for the web, not native Swift implementation |
| [`$mobile-native`](../.agents/skills/mobile-native/SKILL.md) | Web-on-phone interactions, not a substitute for native-platform evidence |
| [`$prototype`](../.agents/skills/prototype/SKILL.md) | Explicitly requested, isolated UI variants; integration follows the user's choice |
| [`$break-ui`](../.agents/skills/break-ui/SKILL.md) | Requested adversarial UI fixtures and reports, not unsolicited production fixes |
| [`$typeui-fundamentals`](../.agents/skills/typeui-fundamentals/SKILL.md) | A concrete hierarchy, control, spacing, typography, feedback, or accessibility gap |
| [shadcn skill (implicit-only)](../.agents/skills/shadcn/SKILL.md) | shadcn/ui registry components, presets, composition; upstream `user-invocable: false`, so do not advertise `$shadcn` as a universally callable selector |
| [`$pick-ui-library`](../.agents/skills/pick-ui-library/SKILL.md) | Explicit only. Compare libraries for an unresolved need |
| [`$improve-animations`](../.agents/skills/improve-animations/SKILL.md) | Review, audit, find, remove, interrupt or diagnose performance. See [motion modes](design/emil-skills.md#select-one-job) |
| [`$animation-vocabulary`](../.agents/skills/animation-vocabulary/SKILL.md) | Precise language for describing and reviewing animation |
| [`$ask-sonner`](../.agents/skills/ask-sonner/SKILL.md) | Sonner toast interactions and usage |
| [`$animate-expo`](../.agents/skills/animate-expo/SKILL.md) | React Native / Expo motion, not web-browser animation |
| [`$write-swift`](../.agents/skills/write-swift/SKILL.md) | Native Swift work when the actual project uses Swift |
| [`$gsap-core`](../.agents/skills/gsap-core/SKILL.md) | GSAP-specific core guidance when the project uses GSAP; preserve existing motion ownership |
| [`$gsap-frameworks`](../.agents/skills/gsap-frameworks/SKILL.md) | GSAP-specific frameworks guidance when the project uses GSAP; preserve existing motion ownership |
| [`$gsap-performance`](../.agents/skills/gsap-performance/SKILL.md) | GSAP-specific performance guidance when the project uses GSAP; preserve existing motion ownership |
| [`$gsap-plugins`](../.agents/skills/gsap-plugins/SKILL.md) | GSAP-specific plugins guidance when the project uses GSAP; preserve existing motion ownership |
| [`$gsap-react`](../.agents/skills/gsap-react/SKILL.md) | GSAP-specific react guidance when the project uses GSAP; preserve existing motion ownership |
| [`$gsap-scrolltrigger`](../.agents/skills/gsap-scrolltrigger/SKILL.md) | GSAP-specific scrolltrigger guidance when the project uses GSAP; preserve existing motion ownership |
| [`$gsap-timeline`](../.agents/skills/gsap-timeline/SKILL.md) | GSAP-specific timeline guidance when the project uses GSAP; preserve existing motion ownership |
| [`$gsap-utils`](../.agents/skills/gsap-utils/SKILL.md) | GSAP-specific utils guidance when the project uses GSAP; preserve existing motion ownership |
| [`$vercel-composition-patterns`](../.agents/skills/vercel-composition-patterns/SKILL.md) | React composition APIs and reusable compound components when relevant |
| [`$tinte`](../.agents/skills/tinte/SKILL.md) | Design-system theme/preset reference when applicable |
| [`$building-components`](../.agents/skills/building-components/SKILL.md) | Accessible reusable component APIs and library architecture |
| [`$anti-ui-slop`](../.agents/skills/anti-ui-slop/SKILL.md) | Evidence-based product-specific interface critique when relevant |
| [`$agent-browser`](../.agents/skills/agent-browser/SKILL.md) | Website inspection, screenshots, interaction, and verification with available runtime |

These are agent selectors, not shell commands. Project responsibilities and
conflict resolution remain in the task's canonical guides. Installed does not
mean applicable, executed, or authorized to deploy, publish, install hooks, or
change access. Reuse one provider per skill; inspect duplicate/global/plugin
providers rather than changing the user's configuration.

## Invocation and portability

Codex discovers repository skills from `.agents/skills/`. Use `/skills` or the
native `$name` selector and a concrete target. Inspect discovery in the actual
client after installation or updates; a folder check does not prove activation.
The upstream metadata and explicit-only instructions are preserved, including
`ask-emil`, `learn-taste`, `pick-ui-library` and `prototype`. Do not add overrides or
rewrite their descriptions to force automatic selection. Host implementations
may interpret metadata differently; preserve the skill's contract regardless.

For ChatGPT without native repository-skill activation, follow the index with
available GitHub/file tools: read the entire selected `SKILL.md` and needed
references at the same revision. This is manual application, not an installed
ChatGPT plugin. Preserve explicit-selection restrictions and report missing
runtime/tool access separately. A global installation does not travel to Cloud;
these committed packages do, but binaries, credentials, browsers, and caches do
not. Configure actual runtime needs through the project's environment setup.

The complete upstream skill directories are byte-for-byte copies. Source commits,
source-directory Git tree hashes, and licenses live **outside** those directories
in [the source manifest](../.agents/skill-sources.json) and
[license notices](../.agents/skill-notices/). Keep repository policy outside skill
bodies. Use [maintenance](skills-maintenance.md) for additions, updates, or pruning;
never replace a full skill with a summary or link-only wrapper.

## Inspect copied guidance and invocation

Run `mise exec -- python scripts/skill_packages.py` for offline source-tree and
notice verification; `mise run lint` and `mise run ci` include it. This detects
added, removed, changed, or symlinked package files and executable-mode drift on
the supported POSIX checkouts. It does not execute skills or test external tools.
Keep runtime caches outside these pristine source directories.

For a single selected directory, set `SKILL_DIR` to its actual path:

```sh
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
```

Absent optional `agents/openai.yaml` is normal; do not create one just for this
check. Use the actual host to verify listed names, paths, parse errors, and a
matching authorized invocation. Native discovery is distinct from model selection,
script execution, and application validation.

Official [skill format and discovery](https://learn.chatgpt.com/docs/build-skills),
reviewed October 20, 2026. For substantive JS/TS, also follow the existing
[dependency-provided Intent route](stacks.md#dependency-guidance-and-tanstack).
