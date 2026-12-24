# tysirai.github.io

Source of the TysirAI website, served by GitHub Pages at [tysirai.com](https://tysirai.com).

The framework itself is in [tysirai/tysirai](https://github.com/tysirai/tysirai).

`docs/` is the documentation site of the latest release, served at [tysirai.com/docs](https://tysirai.com/docs/). It is built from the release tag of the framework, not edited by hand: `scripts/build-docs.sh vX.Y.Z` replaces it (it needs git and uv), and the pull request of each release updates it. `docs/VERSION` names the release it was built from.

`assets/tysirai.css` is the shared style of the TysirAI pages (colors for light and dark, font, header, footer, buttons, cards, tables, tags, forms, filter rows, tabs, a wide page and icons). A page links to `https://tysirai.com/assets/tysirai.css` and keeps only the rules of its own content; the documentation keeps its own theme. Class names in this file are added and never renamed, since a change is served to every page at the merge.

The icons are [Lucide](https://lucide.dev) drawings (ISC; `assets/LUCIDE-LICENSE.txt`), used as `<span class="icon icon-search" aria-hidden="true"></span>` and drawn in the color of the text. `scripts/icons.py` writes them into the stylesheet: to add one, add its Lucide name to the list of the script and run it.
