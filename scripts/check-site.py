"""Check rendered links and optionally compare the public site to the build."""
import hashlib
from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.parse import unquote, urljoin, urlsplit
from urllib.request import urlopen


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.links = []
        self.ids = set()
        self.words = []
        self.hidden = False
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag in ("script", "style"):
            self.hidden = True
        if tag == "a" and values.get("href"):
            self.links.append(values["href"])
        if values.get("id"):
            self.ids.add(values["id"])

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.hidden = False

    def handle_data(self, data):
        if not self.hidden:
            self.words.extend(data.split())


base = "https://rustyfile.io"
pages = {}
for path in sorted(Path("dist").rglob("index.html")):
    route = "/" + path.relative_to("dist").as_posix().removesuffix("index.html")
    pages[route] = Page(path.read_text())

errors = []
for route in ("/", "/getting-started/installation/", "/deployment/production/"):
    if route not in pages:
        errors.append(f"Missing {route}")
for route, page in pages.items():
    for href in page.links:
        link = urlsplit(urljoin(base + route, href))
        if link.hostname != "rustyfile.io":
            continue
        target = unquote(link.path)
        if target not in pages:
            if not (Path("dist") / target.lstrip("/")).is_file():
                errors.append(f"{route} links to missing {href}")
        elif link.fragment and unquote(link.fragment) not in pages[target].ids:
            errors.append(f"{route} links to missing anchor {href}")
    if "--live" in sys.argv:
        with urlopen(base + route, timeout=20) as response:
            public = Page(response.read().decode())
        if page.words != public.words or page.links != public.links:
            errors.append(f"{route} differs from production")
    print(route, hashlib.sha256(" ".join(page.words).encode()).hexdigest())

if errors:
    sys.exit("\n".join(errors))
print(f"Verified {len(pages)} pages and {sum(len(p.links) for p in pages.values())} links")
