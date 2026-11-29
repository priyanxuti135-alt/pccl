# PCCL – Purvanchal Creator Cricket League · Season 1 website

Open `index.html` in a browser to run it. No installation needed.

## Folder map

```
pccl-website/
├── index.html            Main page (sections in page order, commented)
├── about.html            About page (story, vision, glance, steps, teams, people, FAQ)
├── news.html             News page (automatic photo gallery)
├── watch-news-folder.py  Automatically refreshes the News photo list in VS Code
├── css/                  Styling – one file per part of the page
│   ├── 01-base.css          colours (:root), fonts, buttons, cards, headings
│   ├── 02-loader.css        loading screen
│   ├── 03-header.css        top ticker + menu
│   ├── 04-hero.css          first screen + Match Centre
│   ├── 05-sliders.css       swipe arrows / dots
│   ├── 06-teams-captains.css
│   ├── 07-fixtures-table.css
│   ├── 08-content-cards.css reels, gallery, leaders, awards, price rows
│   ├── 09-sponsors.css      sponsor logo tiles
│   ├── 10-footer.css        footer, social icons, "Designed by"
│   ├── 11-extras.css        about steps, awards highlight, team logos
│   ├── 12-influencers.css   influencer cards
│   ├── 13-registered.css    registered influencers (auto-scrolling row)
│   ├── 14-about-page.css    styles only used by about.html
│   └── 15-news-page.css     styles only used by news.html
├── js/
│   ├── data.js           ★ ALL CONTENT – edit this file for 90% of changes
│   ├── about-data.js     ★ TEXT OF THE ABOUT PAGE (story, vision, FAQ…)
│   ├── about.js          builds about.html (don't edit)
│   ├── news-data.js      ★ ALL NEWS STORIES (add a story = add one block)
│   ├── news.js           builds news.html (don't edit)
│   ├── icons.js          social icon drawings
│   ├── utils.js          helpers (don't edit)
│   ├── render.js         builds each section from data.js
│   ├── ui.js             sliders, menu, loader behaviour
│   └── main.js           starts everything
├── assets/               logos + favicon
│   ├── gallery/          add gallery photos here
│   ├── reels/            add reel videos here
│   ├── news/              news gallery photos; news.jpg is also the homepage popup
│   └── media-manifest.json  generated media file list
└── downloads/            PCCL-Brochure.pdf
```

## "I want to change…"  →  "Edit this"

| Change | Where |
|---|---|
| Registration form link, brochure file, email, WhatsApp number | `js/data.js` → `LINKS` |
| Top scrolling strip text | `js/data.js` → `TICKER` |
| Team names / owners / city / team logo / team photo | `js/data.js` → `TEAMS` (logos are `assets/team-*.png`) |
| Captain name, followers, platform, jersey, photo | `js/data.js` → `CAPTAINS` |
| Match schedule, dates, venue | `js/data.js` → `FIXTURES` |
| Gallery photos / reel videos | Put files in `assets/gallery/` or `assets/reels/`, then run `python3 generate-media-manifest.py` |
| News photos (local) | Put images in `assets/news/`; VS Code watches this folder and the open News page updates automatically |
| Awards / fan experience / media reach | `js/data.js` → `AWARDS`, `FAN_EXPERIENCE`, `MEDIA_REACH` |
| Sponsorship prices | `js/data.js` → `PARTNER_TIERS` |
| Sponsor logos | `js/data.js` → `SPONSORS` (+ put the logo file in `assets/`) |
| Leadership names | `js/data.js` → `LEADERS` |
| Influencer cards (photo, name, Instagram handle) | `js/data.js` → `INFLUENCERS` |
| Registered influencers (photo + Instagram) | `js/data.js` → `REGISTERED` |
| Instagram / YouTube / Facebook / X links | `js/data.js` → `SOCIAL` (paste the link in `url`) |
| News stories, categories, dates, images | `js/news-data.js` → `NEWS`, `NEWS_CATEGORIES` |
| About page text: heading, story, vision/mission, glance boxes, FAQ | `js/about-data.js` → `ABOUT_PAGE` |
| Loading screen length, team colours | `js/data.js` → `SETTINGS` |
| Hero heading, About paragraph, Match Centre info, footer text | `index.html` |
| Brand orange / green colours | `css/01-base.css` → `:root` |
| Sponsor tile sizes | `css/09-sponsors.css` |

## Adding a sponsor logo

1. Put the image in `assets/` (e.g. `assets/acme.png`). Trim empty margins first.
2. In `js/data.js` → `SPONSORS`, change the tile:
   `{ name: "Acme", img: "assets/acme.png", bg: "#ffffff" }`
3. `bg` = tile background (use the logo's own background colour so it blends in).
   The logo scales to fit the tile automatically.

## Adding gallery photos and reel videos

1. Put image files (`.jpg`, `.jpeg`, `.png`, `.webp`, `.gif`, `.avif`) in `assets/gallery/`.
2. Put video files (`.mp4`, `.webm`, `.ogg`, `.mov`) in `assets/reels/`.
3. From the website folder, run `python3 generate-media-manifest.py`.
4. Refresh the page. Include the generated `js/media-manifest.js` and media files when uploading the site.

The script manifest is used instead of browser folder scanning so the gallery works when opening `index.html` directly as well as when hosted.

## Adding News photos and updating the homepage popup

Put any supported image file (`.jpg`, `.jpeg`, `.png`, `.webp`, `.gif`, `.avif`) in `assets/news/`. When this project is open in VS Code, it watches the folder and the open News page updates automatically; no command, filename numbering, or code edits are needed. Allow the VS Code automatic task if prompted.

The homepage popup uses `assets/news/news.jpg`. That image also appears in the News gallery.

## Adding a team / captain

Add one more `{ ... }` line to **both** `TEAMS` and `CAPTAINS` (same position), and one
more colour in `SETTINGS.teamColors` if you go past six.

## Uploading the website

All pages (`index.html`, `about.html`, `news.html`) share the same css/js/assets. Upload the **whole folder** (keep the structure) to your hosting. `index.html` must stay
at the top level next to the `css`, `js`, `assets` and `downloads` folders.
