import json
from collections import Counter

from bs4 import BeautifulSoup
from markdown_it import MarkdownIt


def check_evidence(root):
    """Compare the rendered catalogue, index and topic pages to the JSON exports."""
    md = MarkdownIt("commonmark", {"html": True}).enable("table")

    def page(name):
        return BeautifulSoup(md.render((root / name).read_text(encoding="utf-8")), "html.parser")

    def same(actual, expected, where):
        if actual != expected:
            raise ValueError(f"{where}: expected {expected!r}, got {actual!r}")

    topics = json.loads((root / "data/topics.json").read_text(encoding="utf-8"))
    ledger = json.loads((root / "data/ledger.json").read_text(encoding="utf-8"))
    records = {r["row_id"]: r for r in ledger}
    counts = Counter(r["topic"] for r in ledger)
    cards = page("CATALOGUE.md").select("details")
    headings = page("EVIDENCE.md").select("h3")
    same(len(cards), len(topics), "Catalogue topic count")
    same(len(headings), len(topics), "Evidence topic count")
    same({p.stem for p in (root / "evidence").glob("*.md")}, {t["id"] for t in topics}, "Topic files")
    fields = {
        "Setting": "benchmark_or_setting", "Model": "model", "Sample": "n_tasks",
        "Outcome": "outcome_measured", "Baseline": "baseline_arm", "Baseline result": "baseline_success",
        "Comparison": "technique_arm", "Comparison result": "technique_success", "Effect": "effect_points",
        "Cost": "cost_multiple", "Flags": "flags", "Read depth": "read_depth", "Consistency check": "consistency_check",
        "Applicability uncertainty": "applicability_flag", "Review note": "review_note",
    }
    for topic in topics:
        key, ex = topic["id"], topic["example"]
        n = counts[key]
        same(topic["entries"], n, f"{key} entry count")
        count = "1 entry" if n == 1 else f"{n} entries"
        path = f"evidence/{key}.md"
        title = f"{key} · {topic['name']}"
        action = (ex["action"] + (f" “{ex['prompt']}”" if ex["prompt"] else "")).strip()
        matching = [card for card in cards if card.find("a", href=path)]
        same(len(matching), 1, f"Catalogue link to {path}")
        card = matching[0]
        label = f"{key} · {count if n else 'No entries'}"
        same(card.summary.text, f"{ex['problem']} · {label}", f"{key} summary")
        same(card.find("a", href=path).text, label, f"{key} link label")
        same(card.find_previous("h2").text, ex["section"], f"{key} group")
        same([p.text for p in card.select("p")][1:4:2], [action, ex["check"]], f"{key} example")

        section = [h for h in headings if h.text == title]
        same(len(section), 1, f"Index heading {title}")
        details = section[0].find_next_sibling()
        same(details.name, "details", f"{key} evidence dropdown")
        same(details.summary.strong.text, count, f"{key} index count")
        expected = Counter(r["row_id"] for r in ledger if r["topic"] == key)
        same(Counter(tr.td.text for tr in details.select("tbody tr")), expected, f"{key} index IDs")
        for tr in details.select("tbody tr"):
            rid = tr.td.text
            r = records[rid]
            same(tr.td.a["href"], f"{path}#{rid.lower()}", f"{rid} link")
            same([c.text for c in tr.select("td")], [rid, r["technique"], r["model"] or "Unspecified"], f"{rid} index row")

        doc = page(path)
        same(doc.h1.text, title, path)
        same([p.text for p in doc.select("p")[1:5]],
             [ex["problem"], action, "Check the result. " + ex["check"], topic["description"]], f"{key} introduction")
        same(Counter(h.text for h in doc.select("h2")), expected, f"{key} record IDs")
        for h in doc.select("h2"):
            r = records[h.text]
            same(h.find_next_sibling().text, r["technique"], f"{h.text} technique")
            grade = f"Design {r['design_grade']} · Claude — {r['transfer_claude']} · Codex — {r['transfer_codex']}"
            same(h.find_next_sibling().find_next_sibling().text, grade, f"{h.text} applicability")
            table = h.find_next("table")
            actual = Counter(tuple(c.text for c in tr.select("td")) for tr in table.select("tbody tr"))
            wanted = Counter((label, r[k]) for label, k in fields.items() if r.get(k))
            if actual != wanted:
                raise ValueError(f"{h.text} missing {wanted - actual}, unexpected {actual - wanted}")
            source = table.find_next_sibling()
            same(source.text, f"{r['paper_id']} · {r['figure_location']}", f"{h.text} source")
            same(source.a["href"] if source.a else None, r.get("url"), f"{h.text} URL")
