# kadenatate.com

The Kadena Tate brand site. Static HTML, deployed by Cloudflare Pages on every merge to `main`.

The 50 Shades of Paid site (50shadesofpaid.com) is a separate repository. Both sites use one brand kit, the Visual Intelligence Standard, Version 1.1: navy #0B1B31, gold #C9A457, Cormorant Garamond and Inter, wine #8D3445 and oxblood #651B25 on buttons only.

## What is here

| Path | What it is |
|---|---|
| `index.html` | Homepage |
| `work-with-me.html` | The four ways to work with Kadena |
| `the-study.html`, `the-salon.html`, `the-advisory.html` | The three founder offers |
| `strategic-partnerships.html` | For institutions and advisors |
| `journal.html` | The Journal, eight collections |
| `journal/` | 332 Journal pieces |
| `posts/` | 156 Growth Musings pieces |
| `images/journal/` | The drawing for each piece, 1200 x 825 |
| `about.html`, `media.html`, `testimonials.html`, `contact.html`, `legal.html` | Supporting pages |
| `404.html` | Page not found |
| `_redirects` | Old addresses and where they land |
| `sitemap.xml`, `sitemap-pages.xml`, `sitemap-journal.xml` | Sitemaps |
| `llms.txt`, `robots.txt` | For AI assistants and crawlers |
| `STATUS.md` | The project status ledger: what is DONE, what is open, who owns it. Kept off the public site by `_redirects` |

Pages are served without `.html`: `about.html` is `/about`.

## Working rules

- One change per pull request. `journal.html` keeps its body on one line, so two open changes to it collide. Ship Journal page changes one at a time.
- Client quotes are never edited.
- When a page is added, renamed or removed: update the sitemap, `llms.txt` and `_redirects` in the same pull request.
- Retired pages are deleted, with a redirect where a current page replaces them. Nothing retired is kept in the repository's served folders.
- No em dashes. "Revenue strategy," never "revenue architecture." US spelling.

© 2027 50 Shades of Paid International LLC. All Rights Reserved.
