#!/usr/bin/env bash
# Build the documentation site of a TysirAI release into docs/ (served at tysirai.com/docs/).
# Usage: scripts/build-docs.sh v0.1.2
# Needs git and uv. The site is built from the release tag, as docs/stability.md of the
# framework says, so the pages match the released package.
set -euo pipefail
tag="${1:?give a release tag, for example v0.1.2}"
here="$(cd "$(dirname "$0")/.." && pwd)"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
git clone --quiet --depth 1 --branch "$tag" https://github.com/tysirai/tysirai "$work/tysirai"
(cd "$work/tysirai" && uv run --isolated --only-group docs --frozen zensical build --strict)
rm -rf "$here/docs"
cp -r "$work/tysirai/site" "$here/docs"
echo "$tag" > "$here/docs/VERSION"
echo "docs/ now holds the site of $tag"
