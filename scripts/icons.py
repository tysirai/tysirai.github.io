"""Write the icons of assets/tysirai.css from the Lucide files of one version.

Usage: python scripts/icons.py
Needs only the standard library and the network. To add an icon, add its Lucide name to NAMES
and run the script again; the rules between the two markers of the stylesheet are replaced.
An icon is a CSS mask with the SVG in a data URI, so it is drawn in the color of the text and
also reaches the pages on another domain, where a <use> of a sprite file is refused.
"""

import re
import urllib.request
from pathlib import Path

VERSION = "1.96.0"
NAMES = [
    "external-link", "file-text", "code", "download", "copy", "link", "search",
    "arrow-up", "arrow-down", "circle-check", "circle-dashed",
    "image", "type", "audio-lines", "video",
]  # fmt: skip
SOURCE = "https://raw.githubusercontent.com/lucide-icons/lucide/{version}/icons/{name}.svg"
START, END = "/* icons:start */", "/* icons:end */"
HEAD = (
    "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' "
    "stroke-width='2' stroke-linecap='round' stroke-linejoin='round'>"
)


def rule(name: str, svg: str) -> str:
    """The CSS rule of one icon, from the text of its Lucide file."""
    body = re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S).group(1)
    shapes = "".join(re.sub(r"\s+/>", "/>", line.strip()) for line in body.strip().splitlines())
    if not re.fullmatch(r"(<(path|circle|rect|line|polyline|polygon|ellipse) [a-z0-9\"=. -]+/>)+", shapes, re.I):
        raise SystemExit(f"{name}: the file holds more than plain shapes")
    data = (HEAD + shapes.replace('"', "'") + "</svg>").replace("<", "%3C").replace(">", "%3E")
    return f'.icon-{name} {{ --icon: url("data:image/svg+xml,{data}"); }}'


def main() -> None:
    rules = []
    for name in NAMES:
        with urllib.request.urlopen(SOURCE.format(version=VERSION, name=name), timeout=60) as response:
            rules.append(rule(name, response.read().decode("utf-8")))
    path = Path(__file__).resolve().parent.parent / "assets" / "tysirai.css"
    text = path.read_text("utf-8")
    before, rest = text.split(START)
    after = rest.split(END)[1]
    path.write_text(before + START + "\n" + "\n".join(rules) + "\n" + END + after, "utf-8", newline="\n")
    print(f"{len(rules)} icons of Lucide {VERSION} written to {path.name}")


if __name__ == "__main__":
    sample = '<svg a="b">\n  <path d="M1 2h3" />\n  <circle cx="1" cy="2" r="3" />\n</svg>'
    assert rule("x", sample).startswith('.icon-x { --icon: url("data:image/svg+xml,%3Csvg ')
    assert "%3Cpath d='M1 2h3'/%3E%3Ccircle cx='1' cy='2' r='3'/%3E%3C/svg%3E" in rule("x", sample)
    main()
