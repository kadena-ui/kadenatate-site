# kadenatate.com: Project Status Ledger

The single source of project state for kadenatate.com. Every session that changes anything updates this file before it ends. Nothing is deleted or renumbered: new work is added, finished work is marked DONE.

Started December 15, 2026. Last updated: December 15, 2026.

The 50 Shades of Paid site keeps its own ledger in its own repository. The shared launch punch list for both sites lives in Kadena's Claude workspace: "Launch punch list: January 15, 2027."

## Dates that govern the work

| Date | What happens |
|---|---|
| January 9, 2027 | Freeze. Nothing new after this date, fixes only. |
| January 12, 2027 | Kadena walks the site as a stranger: every page, form and booking link. |
| January 14, 2027 | Go or no-go. |
| January 15, 2027 | Launch, together with the 50 Shades of Paid MVP. |
| February 14, 2027 | The Study opens for purchase. |

## Decisions (Kadena)

- DECIDED December 15, 2026: the site launches January 15, 2027.
- DECIDED December 15, 2026: The Study opens February 14, 2027. Until then its page stays on opening notice.
- DECIDED December 14, 2026: there are four ways to work with Kadena, never three. The fourth is the strategic partnership.
- DECIDED December 14, 2026: the contact form is for purchase support and strategic partnership inquiries only.
- DECIDED December 8, 2026: support@50shadesofpaid.com is the support address everywhere on the site.
- DECIDED December 7, 2026: the menu label for the testimonials page is "Case Studies."
- DECIDED December 5, 2026: the new blog is called The Journal. Old posts are never deleted.
- DECIDED December 5, 2026: changes ship on a branch with a pull request. Nothing goes live until Kadena merges.
- DECIDED December 4, 2026: Visual Intelligence Standard, Version 1.1, is the one brand kit for both sites.

- DECIDED December 17, 2026: the January 5 Journal piece, with its drawing and motion, is the pattern for January 2027 (K-35).
- DECIDED December 17, 2026: scheduled Journal pieces keep publishing at 6:00 am during the January 9 freeze. All are loaded by January 8 (K-37).
- DECIDED December 17, 2026: the Journal never republishes the same thing. A familiar topic returns only with a more nuanced perspective.

## DONE

69 pull requests merged, December 4 to December 14, 2026. Grouped by what they delivered.

| What is DONE | When | Pull requests |
|---|---|---|
| Brand kit Version 1.1 applied; new header and footer navigation; button reds matched to 50shadesofpaid.com | Dec 4 to Dec 7 | 1, 2, 3, 42 |
| Site refresh: nine pages, The Journal and the December 2026 offers went live | Dec 6 | 4, 5, 14 |
| Search pack: canonical tags, share tags, schema, robots.txt, sitemaps, llms.txt; Google Search Console verification file | Dec 6 | 10, 11, 35 |
| Labeled images for every drawing; Growth Musings schema upgraded | Dec 7 | 36 |
| The Journal: carousel covers, image folder renamed for The Journal, intro in Kadena's words, collections that open and close | Dec 6 to Dec 7 | 6, 12, 13, 30, 34, 37 |
| Growth Musings: the earlier posts joined The Journal as its own collection, in the new pattern, with a filter by growth model | Dec 6 | 15 to 29, 31, 32, 33 |
| The Journal: Behind Closed Doors pieces added | Dec 8 | 53, 55 |
| Footer and old addresses: Newsletter opens LinkedIn, Canvas removed, old pages retired with redirects, README rewritten | Dec 6 to Dec 7 | 9, 43 |
| Homepage: collection labels as gold eyebrows; four ways below the proof; collections in two columns | Dec 6 to Dec 7 | 8, 41 |
| Work with Me page and the Strategic Partnerships page, navy heroes | Dec 7 | 38, 39, 40, 45 |
| About and Media: possibility-led wording | Dec 7 | 44 |
| Case Studies page: twelve case studies at the top, testimonials in a drop-down, drawings tightened, present tense, founder links | Dec 7 to Dec 8 | 46 to 52, 56, 57 |
| Newsletter name changed from Revenue Remix to 50 Shades of Paid | Dec 8 | 54 |
| Legal page: December 8 policies text, new footer, support email, cookie choices and Cookie Preferences link | Dec 6 to Dec 8 | 7, 58 |
| The Study: page rebuilt around what the founder wants, gold Request opening notice button, second testimonial, "You are on the list" confirmation page | Dec 14 | 59, 62, 63, 64, 65 |
| The Advisory card: one sentence, on The Salon and The Advisory pages | Dec 14 | 60, 61 |
| Contact page: four ways to reach Kadena with booking links, Media tile, Support and Partnership Inquiries form | Dec 14 | 66, 67, 68, 69 |

Also DONE, outside the repository:

- Kit form "The Study Invitation" created; Kadena tested the opening-notice email herself (Dec 13).
- The three Acuity booking links on the contact page checked by Kadena (Dec 14).
- Legal policies text sent to the attorney for review (Dec 8).

## OPEN: before the January 15, 2027 launch

| # | Task | Owner | Due |
|---|---|---|---|
| K-01 | Confirm The Salon sales page is complete. The Study and The Advisory pages were declared complete; The Salon was still in progress on December 5. | Kadena | Dec 18 |
| K-02 | Get the attorney's edits on the legal policies. Open with him: the exact company name (Intl LLC or International LLC) and whether the LinkedIn tag changes the do-not-share statements. | Kadena | Dec 18 |
| K-03 | Send the media kit and photos. | Kadena | Dec 22 |
| K-04 | Media page: build the Media Kit with the four bios and link it from About. Two "Coming soon" items still show on the Media page. | Claude builds, Kadena merges | Jan 5 |
| K-05 | Kit forms for The Salon and The Advisory applications. All site forms go to Kit. | Kadena and Claude | Jan 5 |
| K-06 | Strategic Partnerships: the two buttons open an email. Wire them to applications once Kadena designs them, or confirm email is fine for launch. | Kadena | Jan 5 |
| K-07 | Details for the three remaining case study founders. Optional for launch. | Kadena | Jan 5 |
| K-08 | Apply the attorney's edits to the Legal page. Waits on K-02. | Claude builds, Kadena merges | Jan 6 |
| K-09 | Google Analytics and the LinkedIn tag, loading only after cookie consent (`cookie-consent.js`). Neither is on the site yet. | Claude builds, Kadena supplies the IDs | Jan 7 |
| K-10 | Payment links for The Salon and The Advisory, if either takes payment on the site. | Kadena | Jan 7 |
| K-11 | ADA, AEO, SEO, GEO and schema check across the site, with the ship check. | Claude | Jan 8 |
| K-12 | Recount The Journal. `llms.txt` says 301 pieces; `sitemap-journal.xml` lists 302 addresses. Make every count agree. | Claude | Jan 8 |
| K-13 | Decide whether www should redirect to the apex address, or the reverse. Both answer today; canonical tags point to the apex. | Kadena | Jan 8 |
| K-14 | Shorten the titles and descriptions that run long. | Claude builds, Kadena merges | Jan 8 |
| K-15 | Resubmit `sitemap.xml` in Google Search Console and Bing after the last merge. | Kadena | Jan 13 |
| K-16 | Walk the site as a stranger: every page, form and booking link. | Kadena | Jan 12 |
| K-17 | Fix what the walk-through finds; final ship check. | Claude builds, Kadena merges | Jan 13 |

## OPEN: the January 2027 Journal, one piece a day at 6:00 am Dallas time

| # | Task | Owner | Due |
|---|---|---|---|
| K-36 | Batch one (January 1 to 11) is written, drawn, animated and tested. Batch two is January 12 to 21. Batch three is January 22 to 30. Load every one into `queue/` before the freeze. | Claude builds, Kadena merges | Jan 8 |

How it works: each piece waits in `queue/`. `.github/workflows/journal-6am.yml` runs `scripts/publish_journal.py`, which publishes whatever is due. To pull a piece, delete its folder. To move it, change the date in the folder name, `card.json` and `post.html`.

## OPEN: due February 14, 2027 (The Study opens)

| # | Task | Owner |
|---|---|---|
| K-20 | The Study page: change from opening notice to open for purchase. | Claude builds, Kadena merges |
| K-21 | The Study payment link, and what a buyer receives on day one. | Kadena |
| K-22 | Clean up and strengthen the Digital Business Build workbook. | Kadena and Claude |
| K-23 | The portal at /portal, Participant Edition first. | Kadena and Claude |
| K-24 | Send the opening email to everyone on The Study Invitation list. | Kadena |

## After launch

| # | Task |
|---|---|
| K-30 | Seven more case studies, after Kadena speaks with each founder. |
| K-31 | A 35-second video for each Journal post. |
| K-32 | Repurpose the old blog posts and carousels into the new-style graphics. |
| K-33 | Remove the unused stock photos from `images/`. |
| K-34 | Team Training and licensed facilitation. Not offered yet; Kadena speaks with her IP attorney first. |

## Counts (taken from the repository, December 15, 2026)

| What | Count | Where it was counted |
|---|---|---|
| Pull requests merged | 69 | GitHub |
| Journal pieces | 176 | `journal/` |
| Growth Musings posts | 124 files named `post_`, plus one carousel page | `posts/` |
| Addresses in the pages sitemap | 11 | `sitemap-pages.xml` |
| Addresses in the Journal sitemap | 302 | `sitemap-journal.xml` |
| Redirects | 16 | `_redirects` |

Recount before quoting any of these.

## How to keep this file

1. Update it at the end of every session that changes anything, in the same pull request as the change when there is one.
2. Mark finished work DONE with the date and the pull request number. Move it to the DONE table. Keep its K number.
3. New tasks take the next free K number. Never reuse or renumber.
4. Record each ruling under Decisions with its date, in Kadena's words where she gave them.
5. This file is kept out of the public site by a line in `_redirects`. Keep that line.
