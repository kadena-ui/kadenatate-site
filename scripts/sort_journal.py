"""Order every Journal collection newest first (Kadena, Dec 18, 2026)."""
import re, sys
from pathlib import Path

CARD = re.compile(r'<a class="pcard".*?</a>', re.S)

def sort_sections(html):
    out, pos = [], 0
    for m in re.finditer(r'<div class="pgrid">', html):
        start = m.end()
        # the grid ends where the last card of this run ends
        i, cards = start, []
        while True:
            ws = re.match(r'\s*', html[i:]).end()
            c = CARD.match(html, i + ws)
            if not c: break
            cards.append(c.group(0)); i = c.end()
        if not cards: continue
        key = lambda c: re.search(r'<time datetime="([\d-]+)"', c)[1]
        ordered = sorted(cards, key=key, reverse=True)
        out.append(html[pos:start]); out.append("\n".join(ordered)); pos = i
    out.append(html[pos:])
    return "".join(out)

if __name__ == "__main__":
    p = Path(sys.argv[1] if len(sys.argv) > 1 else "journal.html")
    s = p.read_text(encoding="utf-8"); t = sort_sections(s)
    assert len(CARD.findall(s)) == len(CARD.findall(t)), "card count changed"
    p.write_text(t, encoding="utf-8"); print("sorted newest first:", p)
