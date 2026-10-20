# Upstream source

- Repository: https://github.com/pbakaus/impeccable
- Commit: `dad8dbb3aac21ad1fa236c110315ef4abece23e8`
- Source directory: `.agents/skills/impeccable`
- Selected on: 2026-10-20
- License and applicable notices are included in this package.

## Local changes

- agents/openai.yaml: allow matching project-local implicit invocation; preserve upstream interface fields.

The remaining upstream files are copied byte-for-byte. File identities are in
[the package manifest](../manifest.json). Bundling does not install a runtime,
execute an installer, register subagents, or prove host-native selection.
