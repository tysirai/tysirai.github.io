# tysirai.github.io

Source of the TysirAI website, served by GitHub Pages at [tysirai.com](https://tysirai.com).

The framework itself is in [tysirai/tysirai](https://github.com/tysirai/tysirai).

`docs/` is the documentation site of the latest release, served at [tysirai.com/docs](https://tysirai.com/docs/). It is built from the release tag of the framework, not edited by hand: `scripts/build-docs.sh vX.Y.Z` replaces it (it needs git and uv), and the pull request of each release updates it. `docs/VERSION` names the release it was built from.

`assets/tysirai.css` is the shared style of the TysirAI pages (colors for light and dark, font, header, footer, buttons, cards, tables, tags, forms). A page links to `https://tysirai.com/assets/tysirai.css` and keeps only the rules of its own content; the documentation keeps its own theme.
