---
name: agent-browser
description: Use for local website inspection, screenshots, visual iteration, and WebMCP work. Prefer it by default for those tasks; use other browser actions only within the user's authorization.
---

# Agent Browser

Use Agent Browser first for local website inspection, screenshots, and visual iteration when it is available. Its version-matched skill content is the command reference; load it before invoking the CLI:

```sh
agent-browser skills get core --full
```

For WebMCP discovery or implementation, also load:

```sh
agent-browser skills get webmcp-gen
```

WebMCP is experimental. Check support in the target browser, preserve ordinary UI behavior when unavailable, and verify the page with real screenshots and visual inspection. See [website verification guidance](../../../docs/design/verification.md).

This project copy is a narrow adaptation of the official Agent Browser discovery skill. See [its immutable source record](SOURCE.md), [Agent Browser skills](https://agent-browser.dev/skills), and [WebMCP](https://agent-browser.dev/webmcp).
