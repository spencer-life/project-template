# Upstream source

- Repository: https://github.com/emilkowalski/skills
- Commit: `2d228630ba1446365f614a108cb8252f1feda202`
- Source directory: `skills/review-animations`
- Selected on: 2026-10-20
- License and applicable notices are included in this package.

## Local changes

- SKILL.md: set disable-model-invocation to false, preserving the review-only contract.
- agents/openai.yaml: allow matching project-local implicit invocation; preserve upstream interface fields.

The remaining upstream files are copied byte-for-byte. File identities are in
[the package manifest](../manifest.json). Bundling does not install a runtime,
execute an installer, register subagents, or prove host-native selection.
