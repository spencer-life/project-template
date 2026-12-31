#!/bin/sh
# Optional Linux x86-64 environment provisioning; never a project/CI task.
set -eu
umask 077

[ "$(uname -s):$(uname -m)" = Linux:x86_64 ] || {
    echo 'Cloud Blood setup supports Linux x86-64 only.' >&2; exit 1;
}
[ "$#" -le 1 ] || { echo 'Usage: cloud-blood.sh [verified-archive-directory]' >&2; exit 2; }
archives=${1-}
if [ -n "$archives" ]; then archives=$(cd "$archives" && pwd -P); fi
for tool in rg fd clang ld.lld curl tar sha256sum; do
    command -v "$tool" >/dev/null || { echo "Missing prerequisite: $tool" >&2; exit 1; }
done
root="$HOME/.local/share/cloud-blood-search/v0.0.28"
# Use a private, newly created environment-owned installation tree. Existing
# roots must be non-symlink owner-only directories.
parent=$(dirname "$root")
mkdir -p "$parent"
for dir in "$parent" "$root"; do
    [ ! -L "$dir" ] || { echo "Refusing symlink directory: $dir" >&2; exit 1; }
    if [ -d "$dir" ]; then
        [ "$(stat -c '%u:%a' "$dir")" = "$(id -u):700" ] || {
            echo "Expected private owner-only directory: $dir" >&2; exit 1;
        }
    fi
done
for tool in rg fd; do
    BLOOD_SHIM_OFF=1 "$tool" --version >/dev/null || {
        echo "Original $tool unavailable; preserve a working fallback first." >&2; exit 1;
    }
done
if [ ! -d "$root" ]; then
    stage=$(mktemp -d "$(dirname "$root")/.blood-stage.XXXXXXXX")
    trap 'rm -rf -- "$stage"' 0 HUP INT TERM
    mkdir "$stage/bin" "$stage/log" "$stage/compiler" "$stage/source"
    fetch() {
        name=$1 digest=$2 url=$3
        if [ -n "$archives" ]; then
            cp -- "$archives/$name" "$stage/$name"
        else
            curl --fail --silent --show-error --location --proto '=https' --proto-redir '=https' \
                --connect-timeout 20 --max-time 600 --output "$stage/$name" "$url"
        fi
        printf '%s  %s\n' "$digest" "$stage/$name" | sha256sum --check --status || {
            echo "Integrity check failed: $name" >&2; exit 1;
        }
    }
    fetch blood-0.0.28-linux-x86_64.tar.gz \
        6722f48ec0407017595c0539682077132385607710f1657e3766884a6483365b \
        https://github.com/anomalyco/blood/releases/download/v0.0.28/blood-0.0.28-linux-x86_64.tar.gz
    fetch source-v0.0.28.tar.gz \
        e17887a617fc51a5b75e21d86ca3c5bb9fe53cf51bafbd142d64c20af16fdb31 \
        https://codeload.github.com/anomalyco/blood/tar.gz/refs/tags/v0.0.28
    fetch bgrep-0.1.9-linux-x64.tar.gz \
        329abdc0d96467cb97d56cbfdc4f8c64dff051c97ae284deccbf1e81ac6d37fb \
        https://anoma.ly/release/bgrep/files/329abdc0d96467cb97d56cbfdc4f8c64dff051c97ae284deccbf1e81ac6d37fb/bgrep-0.1.9-linux-x64.tar.gz
    fetch bfd-0.1.5-linux-x64.tar.gz \
        24678737810d733349fb859d10bc9365d0c903a0b89f4a674df3fc1b7a86306d \
        https://anoma.ly/release/bfd/files/24678737810d733349fb859d10bc9365d0c903a0b89f4a674df3fc1b7a86306d/bfd-0.1.5-linux-x64.tar.gz
    tar xf "$stage/blood-0.0.28-linux-x86_64.tar.gz" -C "$stage/compiler"
    tar xf "$stage/source-v0.0.28.tar.gz" -C "$stage/source"
    tar xf "$stage/bgrep-0.1.9-linux-x64.tar.gz" -C "$stage/bin" bgrep
    tar xf "$stage/bfd-0.1.5-linux-x64.tar.gz" -C "$stage/bin" bfd
    (
        cd "$stage/source/blood-0.0.28/apps/blood-tools"
        BLOOD_CALLS=off BLOOD_CPU=generic "$stage/compiler/blood" --db "$stage/db" \
            build blood_tools.main --offline --release -o "$stage/bin/blood-tools"
    )
    rm -rf -- "$stage/compiler" "$stage/source" "$stage/db" "$stage"/*.tar.gz
    (cd "$stage" && sha256sum bin/blood-tools bin/bgrep bin/bfd > SHA256SUMS)
    mv -T --no-clobber -- "$stage" "$root"
    [ ! -d "$stage" ] || { echo 'Install raced another writer; retry after inspection.' >&2; exit 1; }
    trap - 0 HUP INT TERM
fi
# Repeated provisioning verifies the binaries before reuse. Generate shims at the
# final path: upstream embeds that directory in each wrapper.
(cd "$root" && sha256sum --check --status SHA256SUMS)
mkdir -p "$root/shims"
[ ! -L "$root/shims" ] && [ "$(stat -c '%u:%a' "$root/shims")" = "$(id -u):700" ]
"$root/bin/blood-tools" shim rg fd --dir "$root/shims"
"$root/bin/blood-tools" --version
"$root/bin/bgrep" --version
"$root/bin/bfd" --version
printf '%s\n' 'Installed. Set these in the prepared agent environment (not just interactive shell aliases):' \
    'export PATH="$HOME/.local/share/cloud-blood-search/v0.0.28/shims:$HOME/.local/share/cloud-blood-search/v0.0.28/bin:$PATH"' \
    'export BGREP_NO_CACHE=1 BLOOD_CALLS=off' \
    'export BLOOD_SHIM_LOG="$HOME/.local/share/cloud-blood-search/v0.0.28/log/fallback.log"'
