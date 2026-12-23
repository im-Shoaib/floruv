# Floruv — agency website

Static, SEO-optimized website for **Floruv** — the Booked-Job System for high-ticket local service businesses (first test: US home services — HVAC, plumbing, roofing, electrical), plus white-label Laravel/React/WordPress development for US, UK and EU agencies.

## Repo structure
| Path | What it is |
|---|---|
| `docs/` | The built website. GitHub Pages serves this folder. **Don't edit by hand** — it is regenerated. |
| `src/assets/` | CSS, font, logo, favicons and share image. |
| `build.py` | Site generator: page content, SEO titles/descriptions, schema, sitemap. |
| `industries.py` | Content for the 12 industry pages (`INDUSTRY_DATA`) plus their extra sections — customer questions, pages, searches, mistakes, FAQs (`INDUSTRY_EXTRA`). |
| `src/assets/img/work/` | Real project screenshots (client logos, names and contacts blurred). Project details live in `WORK` in build.py. |
| `photos.py` | Photo slots: file name, alt text and Unsplash credit for every photo. A photo only appears on the site when its file exists. |
| `PHOTO-CREDITS.md` | Photographer credits for all Unsplash photos used. |
| `tools/prepare_photos.py` | Crops and converts your generated images (from `photos-src/`) into fast `.webp` files. |
| `blog.py` | Guides/articles (`BLOG_POSTS`). Add a dict to publish a new article — it gets its own page, schema, sitemap entry and cards automatically. |
| `SEO-KEYWORDS.md` | Keyword map and next SEO steps. |
| `SEO-RESEARCH.md` | Competitor research, strategy and the 15-article content plan. |

## Edit and rebuild
1. Change text, prices or settings in `build.py` (prices and domain are in `CONFIG` at the top).
2. Run `python3 build.py` (Python 3, no extra packages needed).
3. Commit and push — `docs/` updates the live site.

Optional: `python3 build.py --preview` builds `preview/` with `index.html` links so you can open pages straight from your computer.

## GitHub Pages
Settings → Pages → Source: **Deploy from a branch** → Branch: `main`, folder: **`/docs`** → Save.

Custom domain (once bought): Settings → Pages → Custom domain → `floruv.com`, add GitHub's A records and a `www` CNAME at your domain provider, then turn on **Enforce HTTPS**.
The site is built for the domain in `CONFIG["site_url"]` (currently `https://floruv.com`); pages also work on a sub-path, but the 404 page and SEO canonical links are only correct on the real domain.

## Before launch
- **Prices:** `CONFIG["prices"]` holds Booked-Job System prices (Launch $995 setup + $149/mo, Growth $1,795 setup + $297/mo with founding setup $1,295 for first 5 clients, Scale $2,995 setup + $497/mo) and `CONFIG["addons"]` the add-on prices. The pricing page, comparison table and cost calculator all read from these — set your own and rebuild.
- **Proof:** Fiverr stats on the site (4.9 rating, 327 reviews, 500+ projects) confirmed by the owner on 2026-12-23. Countries/years figures still to confirm.
- **Promises:** check you're happy with the promises in `promises_html()` (30 days of free fixes, reply within one business day).
- **Forms (Web3Forms):** free plan, recipient `floruvdigital@gmail.com`, form "Floruv Contact Form" for floruv.com (switched 2026-12-23 after FormSubmit host failure). Access key is in `build.py` (public form key).
- **Social profiles:** add LinkedIn / Facebook URLs to `CONFIG["same_as"]`.

## After launch
- Add the site to Google Search Console and submit `/sitemap.xml`.
- Create a Google Business Profile (service-area business).
