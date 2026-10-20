# Upstream source

- Repository: https://github.com/GoogleChrome/modern-web-guidance
- Commit: `65e7edd67e77420eaf02c5df00fdc0521417d809`
- Source directory: `skills/modern-web-guidance`
- Selected on: 2026-10-20
- License and applicable notices are included in this package.

## Local changes

- agents/openai.yaml: allow matching project-local implicit invocation; preserve upstream interface fields.

The remaining upstream files are copied byte-for-byte. File identities are in
[the package manifest](../manifest.json). Bundling does not install a runtime,
execute an installer, register subagents, or prove host-native selection.
