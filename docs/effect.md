# Adopt Effect when the application needs it

Effect is an optional TypeScript library, not a template default.
Consider it when the application has several interacting typed failures,
retry policies, concurrency, resources with cleanup, or dependency injection
that ordinary functions and existing framework facilities no longer express
clearly. Use aube for package operations while preserving the project's
supported lockfile and workspace boundaries. For a new project, use the
`pnpm-lock.yaml` choice documented in [stacks](stacks.md); don't add a second
lockfile.

## Add it to the application

Preserve the project's current Effect major unless a migration is requested.
The following verified command is an example for a new project choosing v4;
check the current release and support status when adopting later. The
[Effect 4.0 announcement](https://effect.website/blog/releases/effect/40)
describes the stable release and package scope:

```sh
mise exec -- aube add effect@4.0.0
```

Effect v4 requires TypeScript 5.9 or newer in strict mode, as described by its
[installation guide](https://effect.website/docs/v4/getting-started/installation).
Preserve an existing compatible TypeScript version and major. If TypeScript is
absent, add a pinned compatible version such as the tested 5.9.3; if the
existing version is too old, check framework compatibility before choosing an
intentional upgrade.
Add Effect to the owning package's manifest and lockfile, and approve only
dependency build scripts whose effects have been reviewed. Keep the project's
current install, scripts, and mise check pipeline as the owner of dependency
setup and validation.

Adopt Effect in bounded modules as their behavior benefits from it. Translate
expected failures into typed errors and compose effects where they cross real
operation boundaries. Use services and layers when a module has actual runtime
dependencies or needs test substitution. Run effects at an outer application
boundary, and use scopes for resources whose lifetime must be closed reliably.
Keep framework routing, rendering, request, and lifecycle boundaries in the
framework; integrate at those edges instead of rewriting the application or
creating a competing service container. Add focused tests for failure,
retry, resource cleanup, and injected services where those behaviors matter.

Follow the [Intent discovery rule in stacks](stacks.md#dependency-guidance-and-tanstack)
before substantive TypeScript work. The tested Effect release did not provide
an Effect skill, so use the official, version-matched documentation and source
as the reference rather than assuming a dependency skill is available. For
Effect `4.0.0`, start with its
[release-pinned LLMS.md](https://github.com/Effect-TS/effect/blob/67ba4e46a11ccda0b6761578bfd22c04ae00167d/LLMS.md),
[scheduling](https://effect.website/docs/v4/scheduling/using-schedules),
[layers](https://effect.website/docs/v4/requirements-management/layers), and
[scope](https://effect.website/docs/v4/resource-management/scope) guides.
Read focused examples and tests for the installed release, and import the
published `effect` package in application code. Do not run scripts from a
source mirror or follow contributor instructions outside an upstream
contribution task.

## Optional Effect diagnostics

For projects using Effect, the official [devtools guide](https://effect.website/docs/v4/getting-started/devtools)
offers this agent setup request:

> Install and enable <https://github.com/Effect-TS/tsgo> in this project using
> `npx @effect/tsgo setup --help`.

`--help` discovers setup options; it does not enable the integration. Check the
current compatibility matrix first; the native integration requires TypeScript
7+. Keep toolchain upgrades intentional and validate Deno compatibility
separately. Review compiler/Oxlint patches and expose diagnostics through the
project's existing mise checks, preserving its package manager and scripts.

## Optional source reference

If agents need the upstream implementation, a project may add this manual
mise task after adopting Effect. Commit dependency and configuration changes
first; the task requires a clean Git worktree. In a workspace, set the task's
`dir` to the owning package that declares Effect. The task reads the installed
package version there, then runs Git operations from the repository root. It
fetches the matching upstream release tag, checks the upstream package version,
then records the exact source commit in a squashed subtree under `repos/effect`.
It changes Git history and downloads upstream source. Review its effects and
run it explicitly when needed; it is not part of setup or CI. Re-running with
the same installed version is a no-op. Run it again after intentionally
updating Effect to refresh the reference.

```toml
[tasks."effect:reference"]
description = "Mirror the installed Effect release for read-only reference"
# In a workspace, set this to the owning package, for example:
# dir = "apps/web"
run = '''
set -eu
installed="$(node -p "require('effect/package.json').version")"
repo_root="$(git rev-parse --show-toplevel)"
cd "$repo_root"
if test -n "$(git status --porcelain)"; then
  echo "Effect reference requires a clean worktree" >&2
  exit 1
fi
if test -f repos/effect/packages/effect/package.json; then
  current="$(node -p "require('./repos/effect/packages/effect/package.json').version")"
  if test "$current" = "$installed"; then
    echo "Effect $installed already referenced"
    exit 0
  fi
fi
url=https://github.com/Effect-TS/effect.git
git fetch --no-tags "$url" "refs/tags/effect@$installed"
source="$(git rev-parse 'FETCH_HEAD^{commit}')"
source_version="$(
  git show "$source:packages/effect/package.json" |
    node -p 'JSON.parse(require("node:fs").readFileSync(0, "utf8")).version'
)"
if test "$source_version" != "$installed"; then
  echo "Installed Effect $installed does not match upstream $source_version" >&2
  exit 1
fi
if test -d repos/effect; then
  git subtree --quiet merge --prefix=repos/effect "$source" --squash \
    >/dev/null
else
  git subtree --quiet add --prefix=repos/effect "$source" --squash \
    >/dev/null
fi
'''
```

Before importing the mirror, exclude it from application workspace membership,
typecheck, lint, and test discovery, while retaining repository security and
license scanning. Append `**/repos/effect/**` to Renovate `ignorePaths`; preserve
inherited patterns because the option replaces instead of merges them. A normal
clone includes this tracked source; if only
remote file-reading tools are available, use the release-pinned official docs
or hand off instead of trying to execute the optional task.

References: [Git subtree manual](https://github.com/git/git/blob/master/contrib/subtree/git-subtree.adoc),
[Renovate `ignorePaths`](https://docs.renovatebot.com/configuration-options/#ignorepaths),
[aube lockfiles](https://aube.sh/package-manager/lockfiles.html).
