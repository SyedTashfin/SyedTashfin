"""Fail on broken relative README links or an invalid tracked SVG."""
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
text = (ROOT / "README.md").read_text(encoding="utf-8")
for match in re.finditer(r"\]\(([^\s)]+)\)", text):
    url = urlsplit(match.group(1))
    if url.scheme or url.netloc or not url.path:
        continue
    path = (ROOT / unquote(url.path)).resolve()
    assert path.is_relative_to(ROOT) and path.exists(), "broken local README ref"
for path in (ROOT / "assets").glob("*.svg"):
    ET.parse(path)
print("Local README references and tracked SVG documents verified.")
