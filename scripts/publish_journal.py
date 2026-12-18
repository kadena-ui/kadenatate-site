#!/usr/bin/env python3
"""Publish every queued Journal piece whose date has arrived.

Each piece waits in queue/<date>-<slug>/ as post.html, drawing.jpg and card.json.
Publishing moves the page and drawing into place and updates journal.html,
sitemap-journal.xml, llms.txt, README.md and the "Next" link on the piece before it.
Safe to run twice: a piece that is already live is skipped.

  python3 scripts/publish_journal.py                 publish what is due today, Dallas time
  python3 scripts/publish_journal.py --date 2027-01-05
  python3 scripts/publish_journal.py --check         list the queue and test every piece
"""
import argparse, datetime as dt, html, json, pathlib, re, shutil, sys
from zoneinfo import ZoneInfo

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://kadenatate.com"
esc = lambda t: html.escape(t, quote=False)


sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from sort_journal import sort_sections

def read(p): return (ROOT / p).read_text(encoding="utf-8")
def write(p, s): (ROOT / p).write_text(s, encoding="utf-8")


def once(s, old, new, what):
    if s.count(old) != 1: sys.exit(f"STOP: expected one {what}, found {s.count(old)}")
    return s.replace(old, new)


def schema(page, where):
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S):
        try: return json.loads(block)
        except ValueError as e: sys.exit(f"STOP: schema in {where} does not parse: {e}")
    sys.exit(f"STOP: no schema in {where}")


def load():
    out = []
    for d in sorted((ROOT / "queue").glob("20*/")):
        c = json.loads((d / "card.json").read_text(encoding="utf-8")); c["dir"] = d
        page = (d / "post.html").read_text(encoding="utf-8"); post = schema(page, d.name)["@graph"][0]
        url = f"{SITE}/journal/{c['slug']}"
        bad = [m for ok, m in [
            (d.name == f"{c['date']}-{c['slug']}", "folder name does not match date and slug"),
            (post["headline"] == c["title"], "headline does not match card"),
            (post["datePublished"] == c["date"], "schema date does not match card"),
            (f'<link rel="canonical" href="{url}">' in page, "canonical address is wrong"),
            ("<!--PREV-->" in page, "Previous link marker is missing"),
            ("\u2014" not in page.split("</head>")[1], "em dash in the page"),
            ((d / "drawing.jpg").exists(), "drawing.jpg is missing"),
            (c["section"] != "growth-musings" or c.get("model"), "Growth Musings piece needs a growth model"),
        ] if not ok]
        if bad: sys.exit(f"STOP: {d.name}: " + "; ".join(bad))
        out.append(c)
    return out


def publish(c):
    slug, url = c["slug"], f"{SITE}/journal/{c['slug']}"
    target = ROOT / "journal" / f"{slug}.html"
    if target.exists(): print("already live:", slug); return False
    page = (c["dir"] / "post.html").read_text(encoding="utf-8")
    journal = read("journal.html")

    # The newest Journal piece before this one
    prev = None
    for f in (ROOT / "journal").glob("*.html"):
        s = f.read_text(encoding="utf-8"); m = re.search(r'"datePublished": "([\d-]+)"', s)
        if m and m[1] < c["date"] and (prev is None or m[1] > prev[0]): prev = (m[1], f, s)
    _, pf, ps = prev
    ptitle = re.search(r"<h1>(.*?)</h1>", ps, re.S)[1]
    page = page.replace("<!--PREV-->", f'<a href="/journal/{pf.stem}"><small>Previous</small><span>{ptitle}</span></a>')
    nxt = f'<a class="nx" href="/journal/{slug}"><small>Next</small><span>{esc(c["title"])}</span></a></nav>'
    if ps.count("<span></span></nav>") == 1: ps = ps.replace("<span></span></nav>", nxt)

    # Card on the Journal page, first in its collection (newest first)
    drawing = re.search(r"<figure>(<svg.*?</svg>)", page, re.S)[1]
    day = dt.date.fromisoformat(c["date"]); nice = f"{day:%B} {day.day}, {day.year}"
    card = (f'<a class="pcard" href="/journal/{slug}"><span class="art">{drawing}</span><div class="pb">'
            f'<time datetime="{c["date"]}">{nice}</time><h3>{esc(c["title"])}</h3><p>{esc(c["teaser"])}</p>'
            f'<span class="more">Read</span></div></a>\n')
    i = journal.index(f'<section class="coll-sec" id="{c["section"]}"'); j = journal.index("</section>", i)
    sec = journal[i:j]; k = sec.index('<div class="pgrid">') + len('<div class="pgrid">')
    sec = sec[:k] + card.rstrip("\n") + "\n" + sec[k:]
    if c["section"] == "growth-musings":
        bump = lambda m: m[1] + str(int(m[2]) + 1)
        for key in ("all", c["model"]):
            sec, n = re.subn(rf'(data-m="{key}"[^>]*>[^<]*<span>)(\d+)', bump, sec)
            if n != 1: sys.exit(f"STOP: filter button {key} not found")
        sec = re.sub(r"(Showing all )(\d+)", bump, sec)
    journal = journal[:i] + sec + journal[j:]
    if c["section"] == "growth-musings":
        journal = once(journal, 'const M={', f'const M={{"{slug}":"{c["model"]}",', "filter map")
    entry = json.dumps({"@type": "BlogPosting", "headline": c["title"], "url": url,
                        "datePublished": c["date"], "articleSection": c["collection"]}, ensure_ascii=False)
    journal = once(journal, '"blogPost": [', f'"blogPost": [{entry}, ', "Journal list in the schema")

    img = f"{SITE}/images/journal/{slug}.jpg"
    sm = once(read("sitemap-journal.xml"), "</urlset>",
              f"<url><loc>{url}</loc><image:image><image:loc>{img}</image:loc></image:image></url>\n</urlset>", "sitemap end")
    up = lambda m: f"{int(m[1]) + 1}{m[2]}"
    llms = re.sub(r"(\d+)( short pieces, each with a drawing, in eight)", up, read("llms.txt"))
    if c["section"] == "growth-musings": llms = re.sub(r"(\d+)( short pieces on the ways)", up, llms)
    readme = re.sub(r"(\d+)( Journal pieces)", up, read("README.md"))

    schema(page, slug); schema(journal, "journal.html")
    shutil.copy(c["dir"] / "drawing.jpg", ROOT / "images" / "journal" / f"{slug}.jpg")
    pf.write_text(ps, encoding="utf-8"); target.write_text(page, encoding="utf-8")
    journal = sort_sections(journal)
    write("journal.html", journal); write("sitemap-journal.xml", sm); write("llms.txt", llms); write("README.md", readme)
    shutil.rmtree(c["dir"]); print("published:", c["date"], c["title"])
    return True


if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("--date"); a.add_argument("--check", action="store_true"); a = a.parse_args()
    queue = load()
    if a.check:
        for c in queue: print(c["date"], c["collection"], "|", c["title"])
        print(len(queue), "in the queue, all tests passed"); sys.exit()
    today = a.date or dt.datetime.now(ZoneInfo("America/Chicago")).date().isoformat()
    done = [publish(c) for c in queue if c["date"] <= today]
    print(f"{sum(done)} published for {today}")
