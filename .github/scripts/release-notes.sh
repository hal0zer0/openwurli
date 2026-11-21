#!/usr/bin/env bash
# Print a release's notes: its CHANGELOG.md section, without the "## [x.y.z]"
# heading (the release title carries the version and codename).
#
# The rule: a GitHub release's notes ARE its CHANGELOG section. The Release
# workflow publishes this output as the release body, and GitHub appends its
# "Full Changelog" compare link. A later correction to a released section is
# re-published with the same output (gh release edit <tag> --notes-file ...).
#
# Usage: .github/scripts/release-notes.sh <tag> [changelog]
#   tag        e.g. v0.9.1
#   changelog  path to CHANGELOG.md (default: CHANGELOG.md)
#
# Relative Markdown links are rewritten to the file at the tag on GitHub,
# since a release page does not resolve them. Fails if the section is
# missing or empty, so a release cannot go out without notes.
set -euo pipefail

tag="${1:?usage: release-notes.sh <tag> [changelog]}"
changelog="${2:-CHANGELOG.md}"
repo="${GITHUB_REPOSITORY:-hal0zer0/openwurli}"
version="${tag#v}"

# Section body: the lines after "## [version]" up to the next "## [" heading
# or the link-reference block that closes the file ("[x.y.z]: https://...").
section="$(awk -v v="$version" '
    index($0, "## [" v "]") == 1 { found = 1; next }
    found && (/^## \[/ || /^\[[^]]+\]: /) { exit }
    found { print }
' "$changelog")"

# Trim leading and trailing blank lines.
section="$(printf '%s\n' "$section" | sed -e '/./,$!d' | tac | sed -e '/./,$!d' | tac)"

if [ -z "$section" ]; then
    echo "release-notes.sh: no CHANGELOG section for $version in $changelog" >&2
    exit 1
fi

# Rewrite relative links (no URL scheme, not an in-page anchor) to the tag's file.
printf '%s\n' "$section" |
    REPO="$repo" TAG="$tag" perl -pe \
        's{\]\((?![a-zA-Z][a-zA-Z0-9+.-]*:|#)([^)\s]+)\)}{](https://github.com/$ENV{REPO}/blob/$ENV{TAG}/$1)}g'
