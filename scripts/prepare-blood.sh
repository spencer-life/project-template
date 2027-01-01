#!/usr/bin/env bash
# Run once at the end of a Linux development image install, as the agent user.
set -euo pipefail
umask 077
script_dir=$(cd "$(dirname "$0")" && pwd)
if [[ "$(uname -sm)" != "Linux x86_64" ]]; then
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
        ln -s "$(command -v "$target")" "$base/$name"
    fi
done
export PATH="$base:$PATH"
sh "$script_dir/blood-suite.sh" setup "$@"
dest="$HOME/.local/share/setup-blood/activate.sh"
stage=$(mktemp "$dest.XXXXXXXX")
trap 'rm -f -- "$stage"' EXIT
printf '%s\n' 'export PATH="$HOME/.local/share/setup-blood-originals:$PATH"' > "$stage"
sh "$script_dir/blood-suite.sh" env >> "$stage"
# shellcheck disable=SC1090
source "$stage"
sh "$script_dir/blood-suite.sh" doctor
sh "$script_dir/blood-suite.sh" verify
mv -fT -- "$stage" "$dest"
echo "Blood verified. Source $dest from the agent startup environment."
