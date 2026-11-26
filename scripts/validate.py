from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import re
import sys

ROOT = Path(".")
errors = []

class PortfolioParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.references = []
        self.title_count = 0
        self.main_count = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "title":
            self.title_count += 1
        if tag == "main":
            self.main_count += 1
        if "id" in attrs:
            if attrs["id"] in self.ids:
                errors.append(f"Duplicate id: {attrs['id']}")
            self.ids.add(attrs["id"])
        for name in ("href", "src"):
            value = attrs.get(name)
            if value:
                self.references.append((tag, name, value))

html_path = ROOT / "index.html"
if not html_path.is_file():
    errors.append("Missing index.html")
    sys.exit("\n".join(errors))

html = html_path.read_text(encoding="utf-8")
parser = PortfolioParser()
parser.feed(html)

if parser.title_count != 1:
    errors.append("Expected exactly one title element")
if parser.main_count != 1:
    errors.append("Expected exactly one main element")

for tag, name, value in parser.references:
    if value.startswith("#"):
        fragment = value[1:]
        if fragment and fragment not in parser.ids:
            errors.append(f"Broken fragment reference: {value}")
        continue
    if value.startswith(("http://", "https://", "mailto:", "tel:", "data:")):
        continue
    if value.startswith("//"):
        continue
    path = value.split("?", 1)[0].split("#", 1)[0]
    if not path:
        continue
    target = ROOT / path
    if not target.exists():
        errors.append(f"Broken internal reference: {value}")
    if value.startswith("#") and value[1:] not in parser.ids:
        errors.append(f"Broken fragment reference: {value}")

if not (ROOT / "assets/css/style.css").is_file():
    errors.append("Missing assets/css/style.css")
if not (ROOT / "assets/js/main.js").is_file():
    errors.append("Missing assets/js/main.js")

css = (ROOT / "assets/css/style.css").read_text(encoding="utf-8")
if not re.search(r":focus-visible", css):
    errors.append("Missing visible keyboard focus styling")
if "@media (prefers-reduced-motion: reduce)" not in css:
    errors.append("Missing reduced-motion support")

if errors:
    print("Validation failed:")
    print("\n".join(f"- {error}" for error in errors))
    sys.exit(1)

print("HTML structure, internal references, required assets, focus styles, and reduced-motion styles validated.")
