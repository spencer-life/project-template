#!/bin/sh
# Optional Linux agent suite. No repository hooks or global package installs.
set -eu
umask 077
rev=e34a445ceabb35f0df45582f80fb0e989eb2adcf
sha=8f90e7bfbf5abd59d3627853158e82d7b4b2c9e9dbae91b22793e9b2b5674b68
case ${1-} in
    setup|verify|doctor|env) ;;
    *) echo 'usage: blood-suite.sh {setup|verify|doctor|env} [options]' >&2; exit 2 ;;
esac
cache="$HOME/.local/share/setup-blood-archives"
mkdir -p "$cache"
owner=$(id -u)
permissions=$(stat -c '%u:%a' "$cache")
[ ! -L "$cache" ] && [ "$permissions" = "$owner:700" ] || {
    echo "Expected a private archive directory: $cache" >&2
    exit 1
}
stage=$(mktemp -d "$cache/run.XXXXXXXX")
trap 'rm -rf -- "$stage"' EXIT
trap 'exit 1' HUP INT TERM
archive="$cache/$rev.tar.gz"
if [ -n "${SETUP_BLOOD_ARCHIVE:-}" ]; then
    cp -- "$SETUP_BLOOD_ARCHIVE" "$stage/release.tar.gz"
elif [ -f "$archive" ] && [ ! -L "$archive" ]; then
    cp -- "$archive" "$stage/release.tar.gz"
else
    [ "$1" = setup ] || { echo 'Run blood:setup first.' >&2; exit 1; }
    curl -q --proto '=https' --proto-redir '=https' --max-time 120 -fsSL \
        "https://codeload.github.com/spencer-life/setup-blood/tar.gz/$rev" \
        -o "$stage/release.tar.gz"
fi
(
    cd "$stage"
    printf '%s  release.tar.gz\n' "$sha" | /usr/bin/sha256sum --check --status || {
        echo 'The setup-blood archive checksum does not match.' >&2
        exit 1
    }
    tar xzf release.tar.gz --strip-components=1 --no-same-owner \
        "setup-blood-$rev/scripts/setup_blood.py" \
        "setup-blood-$rev/scripts/compat.sh" \
        "setup-blood-$rev/scripts/build-suite.sh" \
        "setup-blood-$rev/scripts/blood-lock.json"
)
if [ "$1" = setup ]; then mv -fT -- "$stage/release.tar.gz" "$archive"; fi
python3 -I "$stage/scripts/setup_blood.py" "$@"
