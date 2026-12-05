#!/usr/bin/env python3
"""Controleert interne links en ankers in de gebouwde site.

Gebruik: check-links.py <map met gebouwde site> [basispad]
Voorbeeld: check-links.py public /raventechniek
Externe links (http, mailto, tel) worden niet gecontroleerd.
"""
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class Pagina(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.ids = [], set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        for naam in ("href", "src"):
            if a.get(naam) and not (tag == "link" and a.get("rel") == "canonical"):
                self.links.append(a[naam])


def main():
    root = Path(sys.argv[1]).resolve()
    basis = "/" + sys.argv[2].strip("/") if len(sys.argv) > 2 and sys.argv[2].strip("/") else ""
    paginas = {}
    for f in root.rglob("*.html"):
        p = Pagina()
        p.feed(f.read_text(encoding="utf-8"))
        paginas[f] = p

    fouten = []
    for f, p in paginas.items():
        for link in p.links:
            u = urlsplit(link)
            if u.scheme or u.netloc:
                continue
            pad = unquote(u.path)
            if not pad:
                doel = f
            elif pad.startswith("/"):
                if basis and not (pad == basis or pad.startswith(basis + "/")):
                    fouten.append(f"{f.relative_to(root)}: {link} valt buiten {basis}/")
                    continue
                doel = root / pad[len(basis):].lstrip("/")
            else:
                doel = f.parent / pad
            if doel.is_dir():
                doel = doel / "index.html"
            if not doel.is_file():
                fouten.append(f"{f.relative_to(root)}: {link} bestaat niet")
            elif u.fragment and doel.resolve() in paginas and unquote(u.fragment) not in paginas[doel.resolve()].ids:
                fouten.append(f"{f.relative_to(root)}: anker {link} bestaat niet")

    for fout in sorted(set(fouten)):
        print("FOUT", fout)
    print(f"{len(paginas)} pagina's gecontroleerd, {len(set(fouten))} fouten")
    sys.exit(1 if fouten else 0)


if __name__ == "__main__":
    main()
