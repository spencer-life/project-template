#!/usr/bin/env bash
# Run once at the end of a Linux development image install, as the agent user.
set -euo pipefail
umask 077
script_dir=$(cd "$(dirname "$0")" && pwd)
platform=$(uname -sm)
if [[ "$platform" != "Linux x86_64" ]]; then
    echo "The Blood suite requires Linux x86-64." >&2
    exit 1
fi
if [[ -x /usr/lib/llvm-19/bin/clang ]]; then
    export PATH="/usr/lib/llvm-19/bin:$PATH"
fi
base="$HOME/.local/share/setup-blood-originals"
mkdir -p "$base"
for pair in fd:fdfind bat:batcat; do
    name=${pair%:*}
    target=${pair#*:}
    if ! command -v "$name" >/dev/null && command -v "$target" >/dev/null && [[ ! -e "$base/$name" ]]; then
        original=$(command -v "$target")
        ln -s "$original" "$base/$name"
    fi
done
export PATH="$base:$PATH"
suite="$script_dir/blood-suite.sh"
sh "$suite" setup "$@"
# Keep the same profile throughout. Only setup should write GitHub runner files.
check_args=()
for option in "$@"; do
    if [[ "$option" != --github ]]; then check_args+=("$option"); fi
done
dest="$HOME/.local/share/setup-blood/activate.sh"
stage=$(mktemp "$dest.XXXXXXXX")
trap 'rm -f -- "$stage"' EXIT
# Expand HOME and PATH when the agent sources the activation file.
# shellcheck disable=SC2016
printf '%s\n' 'export PATH="$HOME/.local/share/setup-blood-originals:$PATH"' > "$stage"
sh "$suite" env "${check_args[@]}" >> "$stage"
# shellcheck disable=SC1090
source "$stage"
sh "$suite" doctor "${check_args[@]}"
sh "$suite" verify "${check_args[@]}"
mv -fT -- "$stage" "$dest"
echo "Blood verified. Source $dest from the agent startup environment."
