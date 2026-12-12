"""Render the catalog and catch duplicate records, stale counts and broken local links."""
import argparse
import csv
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
SECTIONS = {
    "gradients": "Gradients and learning",
    "responses": "Preferences and response selection",
    "evolution": "Evolutionary search and surrogates",
    "theory": "Theory and exact methods",
    "benchmarks": "Benchmarks and evaluation",
    "applications": "Applications",
}
RESOURCES = {"Code", "Benchmark", "Community", "Repository", "Announced", "On request", "Project", ""}
FIELDS = "id track level year venue status title authors approach paper resource url preprint".split()


def ensure(condition, message):
    if not condition:
        raise SystemExit(message)


def read_rows():
    with (ROOT / "papers.csv").open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        ensure(reader.fieldnames == FIELDS, "Unexpected CSV header")
        rows = list(reader)
    ensure(rows, "Empty catalog")
    seen = set()
    for n, p in enumerate(rows, 2):
        def check(ok, message):
            ensure(ok, f"papers.csv line {n}: {message}")

        check(None not in p and None not in p.values(), "column count")
        check(all(p[k].strip() for k in FIELDS[:10]), "missing paper metadata")
        check(all(v == v.strip() and not re.search(r"[\n\r|<>]", v) for v in p.values()), "table delimiter or whitespace")
        check(re.fullmatch(r"[a-z0-9-]+", p["id"]), "id")
        check(re.fullmatch(r"(19|20)\d\d", p["year"]), "year")
        check(p["track"] in SECTIONS, "track")
        check(p["level"] in {"MS", "SM", "MM", "SM/MM", "All"}, "level")
        check(p["status"] in {"published", "accepted", "preprint"}, "status")
        check(p["resource"] in RESOURCES, "resource")
        check(bool(p["url"]) == bool(p["resource"]), "resource and URL must be paired")
        check(p["status"] != "preprint" or not p["preprint"], "duplicate preprint field")
        check(p["status"] == "preprint" or "arxiv.org/abs/" not in p["paper"], "use official venue record")
        keys = ["id:" + p["id"], "title:" + re.sub(r"[\W_]", "", p["title"].casefold())]
        for field in ("paper", "preprint", "url"):
            link = p[field]
            if not link:
                continue
            u = urlsplit(link)
            check(u.scheme == "https" and u.hostname and not re.search(r"[\s()]", link), field)
            if field != "url":
                key = link.casefold().rstrip("/")
                if u.hostname == "arxiv.org":
                    key = re.sub(r"v\d+$", "", key)
                keys.append(key)
        for key in keys:
            check(key not in seen, "duplicate " + key)
            seen.add(key)
    return rows


def table(rows):
    lines = ["| Year | Paper and approach | Resources |", "|:---:|:---|:---|"]
    for p in sorted(rows, key=lambda row: row["year"], reverse=True):
        links = []
        if p["resource"]:
            links.append("[{resource}]({url})".format(**p))
        else:
            links.append("—")
        if p["preprint"]:
            links.append("[arXiv]({preprint})".format(**p))
        venue = p["venue"]
        if p["status"] == "accepted":
            venue += " · accepted"
        paper = ('<a id="paper-{id}"></a>[{title}]({paper})<br>'
                 '`{level}` **{source}** · {approach}').format(source=venue, **p)
        lines.append(f'| {p["year"]} | {paper} | {"<br>".join(links)} |')
    return "\n".join(lines)


def block(doc, tag, value):
    begin, end = f"<!-- {tag} -->", f"<!-- /{tag} -->"
    ensure(doc.count(begin) == doc.count(end) == 1 and doc.index(begin) < doc.index(end), tag)
    return doc.split(begin)[0] + begin + "\n\n" + value + "\n\n" + end + doc.split(end)[1]


def render(doc, rows):
    latest = max(p["year"] for p in rows)
    badges = [
        ("Papers", len(rows), "#papers"),
        (latest, sum(p["year"] == latest for p in rows), "#papers"),
        ("Author%20code", sum(p["resource"] == "Code" for p in rows), "#resources"),
    ]
    stats = " ".join(
        f'[![{label.replace("%20", " ")}](https://img.shields.io/badge/{label}-{number}-10776D?style=flat-square&labelColor=18354D)]({target})'
        for label, number, target in badges
    )
    doc = block(doc, "stats", stats)
    items = []
    for key, label in SECTIONS.items():
        group = [p for p in rows if p["track"] == key and p["status"] != "preprint"]
        if group:
            items.extend([f'<a id="{key}"></a>\n\n### {label}', table(group)])
    drafts = [p for p in rows if p["status"] == "preprint"]
    items.extend(['<a id="preprints"></a>\n\n### Preprints', table(drafts) if drafts else "No current preprints."])
    return block(doc, "catalog", "\n\n".join(items))


def check_links(rendered):
    docs = {p.name: p.read_text(encoding="utf-8") for p in ROOT.glob("*.md")}
    docs["README.md"] = rendered
    for name, doc in docs.items():
        anchors = re.findall(r'<a id="([^"]+)">', doc)
        ensure(len(set(anchors)) == len(anchors), f"Repeated anchors in {name}")
        for url in re.findall(r"\]\(([^)]+)\)", doc) + re.findall(r'<img src="([^"]+)"', doc):
            if url.startswith("https://"):
                continue
            path, _, anchor = url.partition("#")
            dest = path or name
            ensure((ROOT / dest).is_file(), f"{name}: missing {url}")
            if anchor:
                ensure(f'id="{anchor}"' in docs.get(dest, ""), f"{name}: missing {url}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check without writing files")
    args = parser.parse_args()
    papers = read_rows()
    old = README.read_text(encoding="utf-8")
    new = render(old, papers)
    check_links(new)
    if args.check:
        ensure(old == new, "Stale README. Run python3 scripts/catalog.py")
    elif old != new:
        README.write_text(new, encoding="utf-8")
    print(f"Checked {len(papers)} papers and local links.")
