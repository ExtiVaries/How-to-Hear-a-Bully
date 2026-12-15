#!/usr/bin/env python3
"""Check publication routes, anchors, metadata and reproducible generated pages."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import json
import subprocess
import sys
from urllib.parse import unquote, urljoin, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://extivaries.github.io/How-to-Hear-a-Bully/"
PAGES = ["index.html", "notes.html", "practical-guides/index.html",
         "practical-guides/methods.html", "crisis/index.html", "crisis/notes.html",
         "trust/index.html", "trust/notes.html", "pra-release-tracker.html",
         "complain/kmk.html", "complain/index.html", "complain/notes.html",
         "complain/protection.html", "complain/protection-notes.html",
         "middle-class/index.html", "middle-class/worksheet.html",
         "rhetoric-examples.html", "Product-A.html",
         "accountability/oregon-warrantless-arrests.html",
         "accountability/omar-warrant-transparency.html"]


class Document(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.ids, self.links, self.canonicals, self.headings = [], [], [], []
        self.alternates, self.schemas, self.sitemaps = [], [], []
        self._jsonld = None
        self.indexing_blocked = False
        self.h1s = self.mains = 0
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "a" and "href" in attrs:
            self.links.append(attrs["href"])
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonicals.append(attrs["href"])
        if tag == "link" and attrs.get("rel") in ("stylesheet", "alternate", "sitemap"):
            self.links.append(attrs["href"])
        if tag == "link" and attrs.get("rel") == "alternate" and attrs.get("type") == "text/markdown":
            self.alternates.append(attrs["href"])
        if tag == "link" and attrs.get("rel") == "sitemap":
            self.sitemaps.append(attrs["href"])
        if tag == "script" and attrs.get("type") == "application/ld+json":
            self._jsonld = ""
        if tag == "meta" and attrs.get("name", "").lower() in ("robots", "googlebot", "bingbot"):
            self.indexing_blocked |= "noindex" in attrs.get("content", "").lower()
        if tag == "h1":
            self.h1s += 1
        if tag == "main":
            self.mains += 1
        if tag == "h2":
            self.headings.append(attrs.get("id"))

    def handle_data(self, data):
        if self._jsonld is not None:
            self._jsonld += data

    def handle_endtag(self, tag):
        if tag == "script" and self._jsonld is not None:
            self.schemas.append(json.loads(self._jsonld))
            self._jsonld = None


def main():
    failures = []
    before = {name: (ROOT / name).read_bytes() for name in PAGES[2:]}
    subprocess.run([sys.executable, str(ROOT / "scripts/build_suite.py")], check=True)
    subprocess.run([sys.executable, str(ROOT / "scripts/build_kmk_case.py")], check=True)
    for name, content in before.items():
        if (ROOT / name).read_bytes() != content:
            failures.append(f"{name}: generated page was stale; rebuilt it, rerun check")

    docs = {name: Document((ROOT / name).read_text()) for name in PAGES}
    links_checked = 0
    for name, doc in docs.items():
        duplicates = [key for key, count in Counter(doc.ids).items() if count > 1]
        if duplicates:
            failures.append(f"{name}: duplicate IDs {duplicates}")
        if doc.h1s != 1 or doc.mains != 1:
            failures.append(f"{name}: expected one H1 and one main landmark")
        expected = BASE + name.removesuffix("index.html")
        if doc.canonicals != [expected]:
            failures.append(f"{name}: incorrect canonical URL")
        if doc.indexing_blocked:
            failures.append(f"{name}: indexing is blocked by a meta tag")
        if len(doc.alternates) != (0 if name == "Product-A.html" else 1) or doc.sitemaps != [BASE + "sitemap.xml"]:
            failures.append(f"{name}: missing Markdown alternative or sitemap discovery link")
        if len(doc.schemas) != 1:
            failures.append(f"{name}: expected one structured-data record")
        else:
            schema = doc.schemas[0]
            if schema.get("url") != expected or schema.get("isAccessibleForFree") is not True:
                failures.append(f"{name}: structured data has the wrong page identity or access status")
            if name != "Product-A.html" and schema.get("encoding", {}).get("contentUrl") not in doc.alternates:
                failures.append(f"{name}: structured data and Markdown alternative differ")
            if name.startswith(("crisis/", "trust/", "practical-guides/")) and schema.get("license") != "https://creativecommons.org/licenses/by/4.0/":
                failures.append(f"{name}: original prose must carry the approved CC BY 4.0 metadata")
        for href in doc.links:
            resolved = urlsplit(urljoin(BASE + name, href))
            if resolved.netloc != urlsplit(BASE).netloc:
                continue
            prefix = urlsplit(BASE).path
            if not resolved.path.startswith(prefix):
                failures.append(f"{name}: local link escapes the project prefix: {href}")
                continue
            relative = unquote(resolved.path[len(prefix):])
            if not relative or relative.endswith("/"):
                relative += "index.html"
            target = ROOT / relative
            if not target.is_file():
                failures.append(f"{name}: missing destination {href}")
            elif resolved.fragment and target.suffix == ".html":
                target_doc = docs.get(relative) or Document(target.read_text())
                if unquote(resolved.fragment) not in target_doc.ids:
                    failures.append(f"{name}: missing fragment {href}")
            links_checked += 1

    collection = docs["practical-guides/index.html"].schemas[0]
    listed = [item["item"]["url"] for item in collection["mainEntity"]["itemListElement"]]
    visible_targets = {urljoin(BASE + "practical-guides/", href) for href in docs["practical-guides/index.html"].links}
    expected_projects = {"https://dont-pay-a-middleman.vercel.app/", BASE,
                         BASE + "crisis/", BASE + "trust/", BASE + "complain/"}
    if len(listed) != 5 or set(listed) != expected_projects or any(url not in visible_targets for url in listed) or collection["mainEntity"].get("numberOfItems") != 5:
        failures.append("Collection structured data must describe the five visible project links")
    if collection.get("relatedLink") != "https://plantclimatemap.org/" or collection["relatedLink"] not in visible_targets:
        failures.append("The related Plant Climate Map link must be visible and match its metadata")
    reciprocal_notes = 0
    for section, count in (("crisis", 9), ("trust", 7), ("complain", 13)):
        guide, notes = docs[f"{section}/index.html"], docs[f"{section}/notes.html"]
        notes_url = BASE + section + "/notes.html"
        if guide.schemas[0].get("hasPart", {}).get("url") != notes_url or guide.schemas[0].get("citation") != notes_url or notes.schemas[0].get("isPartOf", {}).get("url") != BASE + section + "/":
            failures.append(f"{section}: guide/notes structured relationships differ from their visible links")
        for number in range(1, count + 1):
            if f"n{number}" not in notes.headings:
                failures.append(f"{section}: note {number} is not a semantic heading")
            if f"notes.html#n{number}" not in guide.links or f"index.html#r{number}" not in notes.links:
                failures.append(f"{section}: note {number} is missing its citation or return link")
        reciprocal_notes += count

    companion = docs["complain/protection.html"]
    companion_notes = docs["complain/protection-notes.html"]
    for key in ("bessent", "minab", "prevention"):
        if (key not in companion_notes.headings or
                f"protection-notes.html#{key}" not in companion.links or
                f"protection.html#ref-{key}" not in companion_notes.links):
            failures.append(f"protection: note {key} is missing its citation or return link")
    reciprocal_notes += 3
    if "protection.html" not in docs["complain/index.html"].links or BASE + "complain/protection.html" not in visible_targets:
        failures.append("protection: guide or collection discovery link missing")
    if (companion.schemas[0].get("hasPart", {}).get("url") != BASE + "complain/protection-notes.html" or
            companion_notes.schemas[0].get("isPartOf", {}).get("url") != BASE + "complain/protection.html"):
        failures.append("protection: invalid structured note relationship")

    for source, target in (("index.html", "middle-class/"),
                           ("practical-guides/index.html", "../middle-class/"),
                           ("practical-guides/methods.html", "../middle-class/worksheet.html"),
                           ("middle-class/index.html", "worksheet.html"),
                           ("middle-class/worksheet.html", "./")):
        if target not in docs[source].links:
            failures.append(f"{source}: economic companion link missing: {target}")

    for route in ("Product-A.html", "rhetoric-examples.html"):
        if "/How-to-Hear-a-Bully/" + route not in docs["practical-guides/index.html"].links:
            failures.append(f"{route}: collection discovery missing")
        if BASE + route not in (ROOT / "llms.txt").read_text():
            failures.append(f"{route}: text-index discovery missing")
    for anchor in ("claim-to-consequences", "evaluating-a-change-in-response",
                   "accountability-outcomes", "example-selection", "spending-authority"):
        if docs["practical-guides/methods.html"].ids.count(anchor) != 1:
            failures.append(f"Methods: missing or repeated {anchor}")
    if "practical-guides/methods.html#report-a-correction" not in docs["rhetoric-examples.html"].links:
        failures.append("Rhetoric in Practice: correction route missing")

    for route in ("accountability/oregon-warrantless-arrests.html",
                  "accountability/omar-warrant-transparency.html"):
        if "/How-to-Hear-a-Bully/" + route not in docs["practical-guides/index.html"].links:
            failures.append(f"{route}: collection navigation missing")
        if BASE + route not in (ROOT / "llms.txt").read_text():
            failures.append(f"{route}: text index missing")
        if "../practical-guides/#accountability-case-studies" not in docs[route].links:
            failures.append(f"{route}: return link missing")
        if "license" in docs[route].schemas[0]:
            failures.append(f"{route}: unexpected new reuse grant")

    sitemap = ET.parse(ROOT / "sitemap.xml")
    locations = [element.text for element in sitemap.iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
    expected = [BASE + name.removesuffix("index.html") for name in PAGES]
    if sorted(locations) != sorted(expected):
        failures.append("Sitemap does not match the publication pages")

    if failures:
        print("\n".join(failures), file=sys.stderr)
        return 1
    print(json.dumps({"pages": len(PAGES), "local_links_checked": links_checked,
                      "reciprocal_notes": reciprocal_notes, "generated_pages_current": True,
                      "sitemap_matches": True, "structured_data_and_markdown": True}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
