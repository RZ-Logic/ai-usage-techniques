"""Validate the public sources and render GitHub Pages into _site/."""
import base64
import html
import json
from pathlib import Path
import posixpath
import re
import shutil
from urllib.parse import unquote, urlsplit

from bs4 import BeautifulSoup
import markdown
from markdown_it import MarkdownIt

from check_evidence import check_evidence


TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
SITE = ROOT / "_site"
BANNER = "assets/using-ai-well.webp"
CI = "https://github.com/RZ-Logic/ai-usage-techniques/actions/workflows/ci.yml"
PAGES = ("README", "PRACTICES", "METHODS", "INITIAL", "RESULTS", "CATALOGUE", "DATA")
FILES = ("data/topics.json", "data/revisions.json", "data/filing-grades.json",
         "data/paired-reviews.json", "data/redteam-patches.json", "verify.py", "LICENSE")
NATIVE = MarkdownIt("commonmark", {"html": True}).enable("table")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def slug(text):
    return re.sub("[^a-z0-9 -]", "", text.lower()).replace(" ", "-")


def render(text):
    # GitHub's expandable sections need CommonMark's treatment of HTML blocks.
    if "<details" in text:
        body = NATIVE.render(text)
    else:
        body = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])
    return BeautifulSoup(body, "html.parser")


def guide_text(path):
    """Keep GitHub's dropdowns in Markdown and show workflows side by side on Pages."""
    text = re.sub(r"<!-- github-navigation -->.*?<!-- /github-navigation -->\n\n",
                  "", read(path), flags=re.S)
    if path != "README.md":
        return text

    def finding(match):
        return "**" + html.unescape(match["title"]) + "** " + match["body"]

    text, n = re.subn(
        r"<details(?: open)?>\n<summary><strong>(?P<title>[^\n]+)</strong></summary>\n\n"
        r"(?P<body>[^\n]+)\n\n\*\*How to apply it\.\*\* [^\n]+\n\n</details>",
        finding, text)
    require(n == 2, "Check the findings format in README.md")
    start = text.index("<details>", text.index("## 🧰 My workflows"))
    end = text.index("### The seven practices", start)
    rows = re.findall(
        r"<details>\n<summary><strong>([^\n]+)</strong></summary>\n\n([^\n]+)\n\n"
        r"\*\*How I judge the result\.\*\* ([^\n]+)\n\n\[Full method\]\((METHODS\.md#[^)]+)\)\n\n</details>",
        text[start:end])
    require(len(rows) == 8, "Expected eight README workflows with method links")
    table = ["| Task | Procedure | How I judge the result |", "| --- | --- | --- |"]
    for label, action, check, url in rows:
        table.append(f"| [{html.unescape(label)}]({url}) | {action} | {check} |")
    return text[:start] + "\n".join(table) + "\n\n" + text[end:]


def destination(path, href, anchors):
    """Resolve public relative links against the source document, including fragments."""
    url = urlsplit(href)
    if url.scheme or url.netloc:
        require(url.scheme == "https" and url.netloc, f"{path} invalid URL {href}")
        return None
    dest = posixpath.normpath(posixpath.join(posixpath.dirname(path), unquote(url.path))) if url.path else path
    require(dest in anchors or dest in FILES or dest == "data/ledger.json",
            f"{path} links to an unknown guide file {href}")
    fragment = unquote(url.fragment)
    if fragment:
        require(fragment in anchors.get(dest, ()), f"{path} has a broken anchor {href}")
    if dest.startswith("evidence/"):
        route = "index/" + Path(dest).stem
    elif dest == "EVIDENCE.md":
        route = "index"
    elif dest.endswith(".md"):
        route = Path(dest).stem.lower()
        fragment = fragment.lstrip("-")
    else:
        route = "file/" + dest
    return "#" + route + ("/" + fragment if fragment else "")


def check_sources(paths):
    docs = {name: render(read(name)) for name in paths}
    anchors = {name: {slug(h.get_text()) for h in doc.select("h1,h2,h3,h4")}
               for name, doc in docs.items()}
    count = 0
    for name, doc in docs.items():
        for link in doc.select("a[href]"):
            if destination(name, link["href"], anchors):
                count += 1
        for card in doc.select("details"):
            require(card.select_one("summary strong") and card.select_one("p,table"),
                    f"{name} has an incomplete dropdown")
    for name, n in (("README", 10), ("PRACTICES", 19), ("CATALOGUE", 37), ("EVIDENCE", 37)):
        doc = docs[name + ".md"]
        require(len(doc.select("details")) == n and len(doc.select("details[open]")) == 1,
                f"Check dropdown counts in {name}.md")
    print(f"Checked {len(paths)} Markdown files and {count} internal links")
    return anchors


def prepare_readme(doc, badges):
    # Keep the live CI badge on GitHub. The offline guide needs no remote images.
    ci = doc.find("a", href=CI)
    require(ci and ci.img and ci.img["src"] == CI + "/badge.svg?branch=main",
            "Check the CI badge and its target in README.md")
    ci.decompose()
    require({i["src"] for i in doc.select("a img")} == badges, "Check README badges")
    require(len(doc.find_all("img", src=BANNER)) == 1, "Missing WebP banner")
    for img in doc.select("img"):
        asset = img["src"]
        require(img.get("alt") and asset in badges | {BANNER}, f"Check README image {asset}")
        if asset == BANNER:
            img.find_parent("p")["class"] = "banner"
            img["style"] = "aspect-ratio:3/1"
        else:
            svg = read(asset)
            require(svg.startswith("<svg ") and 'role="img"' in svg, asset)
            img["src"] = "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()
            img.find_parent("p")["class"] = "badges"
    doc.h1.find_next_sibling("p")["class"] = "byline"
    doc.select_one(".badges").find_next_sibling("p")["class"] = "readme-links"


def readme_jumps(doc):
    links = doc.select_one(".readme-links")
    first, *jumps = links.select("a")
    # The main navigation already links to the catalogue.
    jumps.pop(3)
    headings = doc.select("h2")[1:]
    labels = ["Workflows", "Findings", "December tests", "Haiku workflow", "Reading guide", "Limits"]
    require(len(jumps) == len(labels) == len(headings), "Check README section navigation")
    links.clear()
    links.append(first)
    for link, heading, label in zip(jumps, headings, labels):
        link["href"] = "#readme/" + heading["id"].removeprefix("readme--")
        link.string = label
        links.append(" • ")
        links.append(link)


def render_pages(paths, anchors):
    badges = {p.relative_to(ROOT).as_posix() for p in (ROOT / "assets/badges").glob("*.svg")}
    pages, related = {}, {}
    for path in paths:
        if path == "EVIDENCE.md":
            continue  # The searchable index uses the ledger directly.
        doc = render(guide_text(path))
        key = Path(path).stem.lower()
        if key == "readme":
            prepare_readme(doc, badges)
        for link in doc.select("a[href]"):
            route = destination(path, link["href"], anchors)
            if route:
                link["href"] = route
            else:
                link["target"], link["rel"] = "_blank", "noreferrer"
        if path.startswith("evidence/"):
            links = doc.select('a[href^="#practices/"]')
            if links:
                related[Path(path).stem] = [{"href": a["href"], "title": a.get_text()} for a in links]
            continue
        if key != "readme":
            nav = doc.h1.find_next_sibling("p")
            require(len(nav.select("a")) == 7, f"Check navigation in {path}")
            nav.decompose()
        for heading in doc.select("h1,h2,h3"):
            heading["id"] = key + "--" + slug(heading.get_text()).lstrip("-")
        if key == "readme":
            readme_jumps(doc)
        for table in doc.select("table"):
            headers = table.select("thead th")
            for row in table.select("tbody tr"):
                for cell, heading in zip(row.select("td"), headers):
                    cell["data-label"] = heading.get_text(strip=True)
            if len(headers) >= 4:
                table["class"] = "compact"
        pages[key] = str(doc)
    require(len(related) == 20, "Check cross-links between evidence and personal techniques")
    return pages, related


def build():
    check_evidence(ROOT)
    topics = json.loads(read("data/topics.json"))
    rows = json.loads(read("data/ledger.json"))
    paths = [f"{p}.md" for p in (*PAGES, "EVIDENCE")] + [f"evidence/{t['id']}.md" for t in topics]
    pages, related = render_pages(paths, check_sources(paths))
    counts = {
        "techniques": len(BeautifulSoup(pages["practices"], "html.parser").select("details")),
        "catalogue": len(topics),
        "workflows": len(BeautifulSoup(pages["readme"], "html.parser").table.select("tbody tr")),
        "evidence": len(rows),
    }
    for key, n in counts.items():
        svg = read(f"assets/badges/{key}.svg")
        require(re.search(rf"<title>[^<]+: {n}(?: ENTRIES)?</title>", svg), f"Stale {key} badge, expected {n}")

    data = {"PAGES": pages, "TOPICS": topics, "ROWS": rows,
            "DOCS": {name: read(name) for name in FILES}, "RELATED": related}
    shell = read(TOOLS / "site-shell.html")
    require(sorted(re.findall(r"@@(\w+)@@", shell)) == sorted(data), "Check template placeholders")

    def inject(match):
        return json.dumps(data[match[1]], ensure_ascii=False, allow_nan=False).replace("<", r"\u003c")

    body = re.sub(r"@@(\w+)@@", inject, shell)
    (SITE / "assets").mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / BANNER, SITE / BANNER)
    (SITE / "index.html").write_text(body, encoding="utf-8", newline="\n")
    print(f"Built {SITE.name}/index.html with {len(topics)} topics and {len(rows)} records")


if __name__ == "__main__":
    build()
