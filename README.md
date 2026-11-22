# Pranav Raskar – Data Analyst Portfolio (Python + Streamlit)

A premium "Aurora Glass" Data Analyst portfolio built only with Python + Streamlit and custom CSS: animated gradient background, floating glass navbar, animated hero (morphing portrait ring, rotating headline word, floating insight chips), skills marquee, bento About, glass skill tiles, glowing timeline, **filterable projects** (click a tool to filter) with an animated gold-bordered featured project, Certifications, Achievements and a Formspree contact form. Responsive for desktop, tablet and mobile. No React / Next.js / JS framework.

```
portfolio-streamlit/
├── app.py              ← all your content lives at the top (PART 1)
├── styles/style.css    ← colours, fonts, spacing (commented)
├── assets/             ← put your images here
├── requirements.txt
└── .streamlit/config.toml
```

## 1. Images (already included)

`assets/` already contains:

- `profile-pranav.jpg` – your actual photo (converted PNG → JPG, no edits).
- Project thumbnails (the Zipto, Uber, Travel, HR and Food images you supplied, plus a generated Olympics one): `zipto-dark-store-analysis.jpg`, `uber-trip-dashboard.jpg`,
  `travel-dashboard-analytics.jpg`, `olympics-data-visualization.jpg`,
  `hr-analytics-dashboard.jpg`, `food-production-trends.jpg`.

**These thumbnails are cover graphics, not screenshots of your dashboards (some show sample numbers).**
To use a real screenshot, save it in `assets/` with the **same file name** (nothing else to change),
or use a new name and update that project's `"image"` path in `app.py`.
Landscape 16:9 (e.g. 1280×720) fits the cards best.

If an image is missing, the site shows a blue gradient box instead of crashing.

## 2. Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Open http://localhost:8501.

## 3. Deploy on Streamlit Community Cloud (free)

1. Push this folder to a GitHub repository (include `assets/`).
2. Go to https://share.streamlit.io and sign in with GitHub.
3. Click **Create app** → choose your repo, branch `main`, main file `app.py`.
4. Click **Deploy**. Every `git push` updates the live site.

## 4. How to update your site (no need to understand the rest of the code)

Open `app.py`. Everything you edit is in **PART 1 – EDITABLE CONFIGURATION**, with comments at each list.

| I want to… | Where / how |
|---|---|
| **Feature a project (big card)** | Add `"featured": True` to its block in `PROJECTS`. |
| **Change the rotating hero words** | `HERO_WORDS` in `app.py` ("I turn raw data into ___"). |
| **Hide the "More on GitHub" card** | Set `SHOW_GITHUB_CARD = False`. |
| **Edit the hero chips / highlight tiles / section headings** | `HERO_SKILLS`, `HIGHLIGHTS`, `SECTION_TEXT` in `app.py`. |
| **Add a project** | `PROJECTS` list → copy the template from the comment above it, paste it inside the list, edit it. Required: `title`, `description`, `technologies`. Optional: `business_problem`, `analysis`, `key_findings`, `achievement`, `image`, `github`, `demo`. The card appears automatically. |
| **Replace a project image** | Save the new image in `assets/` with the same name, or change that project's `"image"` path. |
| **Remove a project** | Delete its whole `{ ... },` block. |
| **Update a project** | Edit values inside its block. Use `""` for a link you don't have (the button hides). |
| **Add a certification** | `CERTIFICATIONS` list → copy a block, set `name`, `issuer`, `icon` (Font Awesome name like `fa-award`), `link` (Google Drive URL). Optional `image` replaces the icon. |
| **Update the resume** | Change `RESUME_URL`. Upload the PDF to Google Drive → Share → "Anyone with the link" → copy the file ID from `.../file/d/FILE_ID/view` → use `https://drive.google.com/uc?export=download&id=FILE_ID`. |
| **Change the profile picture** | Replace `assets/profile-pranav.jpg` (same name), or put a new image in `assets/` and change `PROFILE_IMAGE`. Crop position: `object-position` under `.profile-image` in `style.css`. |
| **Update LinkedIn / GitHub** | Change `LINKEDIN_URL` / `GITHUB_URL`. |
| **Update skills** | `SKILLS` list → add/remove strings in the `items` lists, or copy a whole category block. |
| **Add an internship / job** | `EXPERIENCE` list → copy a block and edit `position`, `organisation`, `duration`, `description` (bullets), `tools`, optional `link` / `link_label`. |
| **Update education / achievements** | `EDUCATION` and `ACHIEVEMENTS` lists, same copy-a-block approach. |
| **Change colours / fonts / spacing** | `styles/style.css` → the `:root { ... }` block at the top. Look for `/* CHANGE ... HERE */`. |

Save the file; Streamlit reloads automatically (or press **R** in the browser).

## 5. Contact form

Submits to Formspree (`FORMSPREE_ENDPOINT` in `app.py`) and emails `pranavraskar02@gmail.com`.
The success message only appears if Formspree confirms receipt; failures show an error and keep what the visitor typed.

## 6. Testing status

The layout was checked by rendering this app's real HTML + CSS in Chromium (desktop, laptop, tablet and phone widths; no horizontal scroll). **It has not been run inside Streamlit itself** (the build environment could not install it), so the real contact form, link clicks and Streamlit's own page chrome are untested. Run `streamlit run app.py` and report anything that looks off.

## 7. Notes

- **Project filter** buttons are a native Streamlit radio; they list "All" plus every technology used by 2+ projects (automatic). Picking one reruns the page (normal Streamlit behaviour).
- **Active nav-link highlighting** needs JavaScript; links highlight on hover only. Cards fade in on scroll using CSS only (Chrome/Edge/Safari recent versions; other browsers simply show them).
- **Mobile menu** is a pure-CSS dropdown; it stays open after you tap a link (tap the ☰ icon again to close).
- **Nav bar** always has a blurred background.
- Fonts and icons load from Google Fonts / cdnjs, so an internet connection is needed.
