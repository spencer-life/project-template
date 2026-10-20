# Upstream source

- Repository: https://github.com/vercel-labs/agent-skills
- Commit: `063bee94c3f4df8453406c830b0a7df0f2860278`
- Source directory: `skills/react-best-practices`
- Selected on: 2026-10-20
- License and applicable notices are included in this package.

## Local changes

- LICENSE: local attribution and standard MIT terms from the explicit upstream SKILL.md declaration; no separate upstream license file exists.
- agents/openai.yaml: allow matching project-local implicit invocation; preserve upstream interface fields.

The remaining upstream files are copied byte-for-byte. File identities are in
[the package manifest](../manifest.json). Bundling does not install a runtime,
execute an installer, register subagents, or prove host-native selection.
