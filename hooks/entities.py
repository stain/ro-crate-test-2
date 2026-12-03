"""mkdocs hook: show the entity pages inside the specification.

Entity pages are the source of the profile's rules, but are not published as
pages of their own. Where the specification has the marker, this hook inserts
the entity pages as subsections, with the root data entity first.
"""
import re
from pathlib import Path

MARKER = "<!-- entities -->"


def _entity(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    meta, body = (match.group(1), text[match.end():]) if match else ("", text)
    root = re.search(r"(?m)^root:\s*true\s*$", meta) is not None
    title = next((line[2:].strip() for line in body.splitlines() if line.startswith("# ")), path.stem)
    return root, title, body


def _link_to_section(text, prefix=""):
    return re.sub(r"\]\(" + re.escape(prefix) + r"([A-Za-z0-9_.-]+)\.md\)", r"](#\1)", text)


def on_page_markdown(markdown, page, config, files):
    if MARKER not in markdown:
        return markdown
    folder = Path(page.file.abs_src_path).parent / "entities"
    entities = sorted(((path, *_entity(path)) for path in folder.glob("*.md")),
                      key=lambda e: (not e[1], e[2].lower()))
    sections = []
    for path, _, _, body in entities:
        body = re.sub(r"(?m)^(#{1,4}) ", lambda m: "#" * (len(m.group(1)) + 2) + " ", body)
        body = body.replace("\n#### Properties\n", "\n**Properties**\n", 1)
        sections.append(f'<a id="{path.stem}"></a>\n\n{_link_to_section(body).strip()}\n')
    return _link_to_section(markdown, "entities/").replace(MARKER, "\n".join(sections))
