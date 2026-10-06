# UI/UX Pro Max setup and design exploration

For a new UI repository generated from this template, Codex sets up the original
[UI/UX Pro Max skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)
and uses it to explore design directions before implementation. Start with the
user's product goals, audience, platform, visual preferences, references, and
constraints; reuse established design context.

## Set up the upstream skill

Check available skills first using [skill discovery](../skills.md). Reuse an
enabled upstream `ui-ux-pro-max` installation when suitable. Otherwise, with a
compatible Node/npm runtime and registry access, run the requested upstream
installer during new UI project setup:

```sh
npx ui-ux-pro-max-cli@latest init --ai codex --global
```

`--global` installs on the local machine under the user's home directory; it is
not a repository-scoped install. The reviewed Codex target is
`~/.agents/skills/ui-ux-pro-max/`, including `SKILL.md`, scripts, and data. Verify
the actual installer output and installed paths. Keep the upstream `SKILL.md`,
scripts, and data intact; do not maintain a template fork or copy its body into
project guidance. Avoid forcing an overwrite of an existing installation.

Keep the global skill explicit-only so it cannot activate implicitly in unrelated
projects. After installing or reusing it, ensure its `agents/openai.yaml` contains:

```yaml
policy:
  allow_implicit_invocation: false
```

Create this host metadata file if absent; otherwise merge only this policy value,
preserving other metadata and a recovery copy before changing it. This invocation
setting is the intended local configuration; the upstream skill content stays
unchanged. Verify it after updates or reinstallations as well. OpenAI documents
that [explicit skill invocation still works with this policy](https://learn.chatgpt.com/docs/build-skills#optional-metadata).

Read the installed `SKILL.md` and needed references before use. The bundled
search scripts require Python 3; this template already pins Python through mise.
Follow the installed skill's prerequisites and fallback when searches cannot run.
Restart Codex if required for discovery, then verify skill availability and the
explicit-only policy. For applicable design work, include `$ui-ux-pro-max` in the
task or delegation input. When native invocation is unavailable, follow the
selected-skill authority and manual-guidance rules in [skill discovery](../skills.md).
Keep implicit invocation disabled.

Keep this machine setup separate from `mise run setup` and CI. A global install
does not travel with Git clones or establish availability in Cloud or a teammate's
environment. Check each environment and install there when supported; if access
is missing, record the limitation and use available design guidance without
claiming the skill is installed. Record the resolved package version during
setup: `@latest` intentionally follows upstream rather than pinning this template
to the reviewed release.

## Explore and carry forward the direction

Use the installed skill's design-system search for a new product/page or broad
visual direction. Where direction is unresolved, compare a few relevant options
for layout, style, palette, and typography, explaining how each serves the user's
goals. Recommend a direction using the user's preferences and project constraints;
ask only when a material choice remains unresolved. Use focused domain searches
for specific questions and stack guidance only for the established implementation
stack.

Treat search results as candidates. Verify their fit and record selected decisions
in the project's existing design records. If using upstream persistence, reconcile
its output with `DESIGN.md` and actual tokens rather than creating competing
sources of truth. Continue through [Impeccable and editable Figma](workflow.md)
and [browser verification](verification.md) for the applicable scope.

Reviewed on 2026-10-06: upstream
[source](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/477bcb28c9812b385cb51a4605ddf30d7b2266e2),
[CLI documentation](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/477bcb28c9812b385cb51a4605ddf30d7b2266e2/cli/README.md),
and [npm package](https://www.npmjs.com/package/ui-ux-pro-max-cli), version 2.15.0.
Recheck upstream behavior when the installed version differs.
