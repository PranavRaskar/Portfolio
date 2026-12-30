"""
==========================================================================
 PRANAV RASKAR - DATA ANALYST PORTFOLIO  (Python + Streamlit)
==========================================================================
 HOW THIS FILE IS ORGANISED
   PART 1  ->  EDITABLE CONFIGURATION  (the only part you normally edit)
   PART 2  ->  Rendering code          (you do not need to touch this)

 To update your website, scroll through PART 1 and change the text, links,
 and lists. Save the file; Streamlit reloads automatically (or press
 "R" in the browser / restart `streamlit run app.py`).

 Colours, fonts and spacing live in:  styles/style.css  (see comments there)
==========================================================================
"""

import base64
import mimetypes
import re
from html import escape
from pathlib import Path

import requests
import streamlit as st

# ==========================================================================
# PART 1 - EDITABLE CONFIGURATION
# ==========================================================================

# --------------------------------------------------------------------------
# A. PERSONAL INFORMATION
# --------------------------------------------------------------------------
NAME = "Pranav Raskar"                      # Shown in hero title + footer
NAV_LOGO = "PR"                             # Initials shown top-left in the navbar
NAV_TAGLINE = "Data Analyst"                # Small text next to the logo
PAGE_TITLE = "Pranav Raskar | Data Analyst Portfolio"   # Browser tab title

HERO_BADGE = "Data-Driven Insights & Analytics"          # Pill above the title
PROFESSIONAL_TITLE = "Data Analyst | Transforming Data into Insights"
SHORT_INTRO = (
    "Data Analyst skilled in SQL, Python, Excel, Power BI and Tableau. I turn raw "
    "data into actionable business insights through data cleaning, exploratory "
    "analysis, KPI reporting and interactive dashboards."
)

# About Me: each string in this list becomes one paragraph.
# To add a paragraph, add another string inside the brackets.
ABOUT_ME = [
    "I'm a Data Analyst with hands-on experience in data analysis, business "
    "intelligence and performance reporting through internships and analytics "
    "projects. My expertise covers data cleaning, exploratory data analysis (EDA), "
    "ETL, KPI reporting and dashboard development.",
    "I enjoy transforming raw data into actionable business insights and supporting "
    "data-driven decision-making through analytical problem-solving and data "
    "visualization. I am currently completing my Bachelor of Engineering in "
    "Computer Engineering at Dr D.Y. Patil University, Pune.",
]

EMAIL = "pranavraskar02@gmail.com"
PHONE = "+91 87678 38326"                   # Shown on screen
PHONE_LINK = "+918767838326"                # Used for the tap-to-call link (no spaces)
LOCATION = "Pimpri Chinchwad Pune, India"

# Your LinkedIn and GitHub profiles (shown in the About section, hero, contact and footer).
LINKEDIN_URL = "https://www.linkedin.com/in/pranav-raskar"   # UPDATE LINKEDIN HERE
GITHUB_URL = "https://github.com/PranavRaskar"                # UPDATE GITHUB HERE

# UPDATE RESUME: Replace this URL with your latest Google Drive resume download link.
# HOW TO GET A DIRECT DOWNLOAD LINK:
#   1. Upload your resume PDF to Google Drive.
#   2. Right-click the file -> Share -> set access to "Anyone with the link".
#   3. Copy the link. It looks like:
#         https://drive.google.com/file/d/FILE_ID_HERE/view?usp=sharing
#   4. Copy the FILE_ID_HERE part and paste it into this template:
#         https://drive.google.com/uc?export=download&id=FILE_ID_HERE
# (This is the direct-download form of https://drive.google.com/file/d/19AdeehAlYT4DEPFxewIjrRkqLnwuBB8n/view)
RESUME_URL = "https://drive.google.com/uc?export=download&id=19AdeehAlYT4DEPFxewIjrRkqLnwuBB8n"

# CHANGE PROFILE PICTURE: replace the file assets/profile-pranav.jpg with a new
# photo of the same name, OR put a new image inside the `assets` folder and
# change the file name below (e.g. "assets/my-new-photo.jpg").
# The photo is shown as a square; a portrait photo is cropped from near the top
# so your face stays visible (see "object-position" under .profile-image in
# styles/style.css to adjust).
PROFILE_IMAGE = "assets/profile-pranav.jpg"

# Contact form endpoint (Formspree). Messages are emailed to the address
# you registered on formspree.io. Replace the ID if you create a new form.
FORMSPREE_ENDPOINT = "https://formspree.io/f/mjkajrpr"

FOOTER_TEXT = "© 2026 Pranav Raskar | All Rights Reserved"

# Show a "More on GitHub" card at the end of the Projects grid? (True / False)
SHOW_GITHUB_CARD = True

# Small skill chips shown in the hero (the first 4 also float around the hero graphic).
HERO_SKILLS = ["SQL", "Python", "Power BI", "Tableau", "Excel"]

# Words that rotate in the hero line "I turn raw data into ___". Edit freely.
HERO_WORDS = ["dashboards", "insights", "decisions", "KPIs"]

# The strip under the hero is calculated automatically from the lists below
# (number of projects, certifications, skills and experience entries), so it
# never needs editing.

# Section headings: (small label above the heading, heading, optional sentence below).
# Use "" for the sentence to hide it. Keys must not be renamed.
SECTION_TEXT = {
    "about": ("About", "About Me", "A bit about my background and education."),
    "skills": ("Skills", "Skills & Expertise", "The languages, tools and techniques I work with."),
    "experience": ("Experience", "Experience", "Internships and hands-on training."),
    "projects": ("Projects", "Featured Projects", "Analytics projects built with SQL, Excel, Power BI and Streamlit."),
    "certifications": ("Certifications", "Certifications", "Courses and credentials. Click a card to view the certificate."),
    "achievements": ("Achievements", "Achievements", "Hackathon prizes and recognition."),
    "contact": ("Contact", "Get In Touch", "Have a role or project in mind? Let's talk."),
}

# --------------------------------------------------------------------------
# B. PROJECTS
# --------------------------------------------------------------------------
# ALL PROJECTS LIVE IN THE LIST BELOW. The website draws one card per entry,
# in list order, automatically. You never need to touch the rendering code.
#
# HOW TO ADD A NEW PROJECT:
# 1. Copy the TEMPLATE below (the whole { ... }, block incl. trailing comma).
# 2. Paste it inside the PROJECTS list, before the closing bracket ].
#    (Paste it at the TOP of the list to show it first.)
# 3. Fill in the values. Only "title", "description" and "technologies" are
#    required. Every other line is OPTIONAL - delete it or leave it as ""
#    and that part of the card is simply not shown:
#      "business_problem" -> one sentence: what question the project answers
#      "analysis"         -> one sentence: what you did
#      "key_findings"     -> one sentence: what you found (use real numbers only)
#      "achievement"      -> award badge, e.g. "1st Prize - Hackathon Name"
#      "featured"         -> True = shown as a large full-width card (use for your best project)
#      "github" / "demo"  -> links ("" hides that button)
# 4. Save the file. The new card appears automatically.
#
# HOW TO REMOVE A PROJECT: delete its whole { ... }, block.
# HOW TO UPDATE A PROJECT (edit the value after the colon, keep the quotes):
#   change the title        -> "title": "New title"
#   change the description  -> "description": "New text"
#   change the technologies -> "technologies": ["SQL", "Power BI"]  (one tag per item)
#   change the image        -> "image": "assets/new-file.jpg"  (see below)
#   change the GitHub link  -> "github": "https://github.com/..."   ("" hides the button)
#   change the live link    -> "demo": "https://..."                ("" hides the button)
#
# --- PROJECT IMAGES (thumbnail shown at the top of each card) ----------------
# * Every project image is stored inside the  assets/  folder.
# * The "image" value is the path to the file, e.g. "assets/uber-trip-dashboard.jpg".
# * The images supplied with this project are ILLUSTRATIVE thumbnails, not
#   screenshots of your dashboards. To use a real screenshot:
#     1. Take the screenshot (landscape 16:9 looks best, e.g. 1280 x 720 px).
#     2. Save it as .jpg or .png inside the assets/ folder.
#     3. EITHER give it the SAME file name as the current image (it replaces it
#        and you change nothing here), OR use a new file name and update the
#        "image" path in that project's block.
# * To add an image for a NEW project: put the file in assets/, then set
#   "image": "assets/your-file-name.jpg" in the new block.
# * If the file is missing, the card shows a blue gradient box instead.
#
# TEMPLATE TO COPY (complete example):
# {
#     "title": "Sales Performance Dashboard",
#     "description": "Short professional summary of the project (1-2 sentences).",
#     "business_problem": "Which regions and products drive the most revenue?",
#     "analysis": "Cleaned the sales data in SQL and built KPI views in Power BI.",
#     "technologies": ["SQL", "Power BI", "Excel"],
#     "key_findings": "Write a real finding here, or delete this line.",
#     "achievement": "",
#     "featured": False,
#     # UPDATE PROJECT IMAGE: Replace this file inside assets/ and update the image path below.
#     "image": "assets/sales-dashboard.jpg",
#     "github": "https://github.com/PranavRaskar/your-repo",
#     "demo": "https://your-dashboard-link.com",
# },
PROJECTS = [
    {
        "title": "Zipto Dark Store Analysis",
        "description": (
            "Analyzed 52,133 orders across 42 days using MySQL and Excel, and built an "
            "interactive Streamlit dashboard presenting store performance, contribution, "
            "delivery costs and discount analysis."
        ),
        "business_problem": "Evaluate store profitability, delivery efficiency, returns and promotional performance.",
        "analysis": "Order data analysed with MySQL and Excel; results presented in a Streamlit dashboard.",
        "technologies": ["MySQL", "Excel", "Streamlit"],
        "key_findings": "Store S07's 14.01% return rate against the 4.90% network average highlighted a key operational issue.",
        "achievement": "1st Prize - AccioJob Data Analytics Hackathon, Pune",
        "featured": True,
        # UPDATE PROJECT IMAGE: Replace this file inside assets/ and update the image path below.
        "image": "assets/zipto-dark-store-analysis.jpg",
        "github": "https://github.com/PranavRaskar/Zipto-Dark-Store-Analysis",
        "demo": "https://pranavraskar.github.io/Zipto-Dark-Store-Analysis/",
    },
    {
        "title": "Uber Trip Analysis",
        "description": (
            "Analyzed 103.7K bookings and $1.6M in booking value to evaluate trip patterns, "
            "revenue and payment preferences. Interactive Power BI visuals examine peak demand "
            "hours, weekday trends and trip duration to support demand planning and "
            "operational efficiency."
        ),
        "technologies": ["Power BI", "Data Visualization", "KPI Reporting"],
        # UPDATE PROJECT IMAGE: Replace this file inside assets/ and update the image path below.
        "image": "assets/uber-trip-dashboard.jpg",
        "github": "",
        "demo": "https://pranavraskar.github.io/Uber-Trip-Analysis-Power-Bi/",
    },
    {
        "title": "Global Travel and Holiday Trends",
        "description": (
            "Interactive Power BI dashboards analyzing global tourism trends, passenger "
            "traffic and tourism revenue, with dynamic filters to compare patterns across "
            "countries, regions and seasons. Built during the Infosys Springboard internship."
        ),
        "technologies": ["Power BI", "Data Visualization", "Tourism Analytics"],
        # UPDATE PROJECT IMAGE: Replace this file inside assets/ and update the image path below.
        "image": "assets/travel-dashboard-analytics.jpg",
        "github": "https://github.com/PranavRaskar/Interactive-Data-Visualization-of-Global-Travel-and-Holidays/tree/main",
        "demo": "",
    },
    {
        "title": "Olympics SQL Analysis",
        "description": "Comprehensive SQL-based analysis of Olympic medal data and athlete performance metrics across multiple years.",
        "technologies": ["SQL", "Data Analysis"],
        # UPDATE PROJECT IMAGE: Replace this file inside assets/ and update the image path below.
        "image": "assets/olympics-data-visualization.jpg",
        "github": "https://github.com/PranavRaskar/Olympic-SQL-",
        "demo": "",
    },
    {
        "title": "HR Analytics Dashboard",
        "description": "DAX-driven insights dashboard for employee retention analysis and workforce planning.",
        "technologies": ["Power BI", "DAX", "HR Analytics"],
        # UPDATE PROJECT IMAGE: Replace this file inside assets/ and update the image path below.
        "image": "assets/hr-analytics-dashboard.jpg",
        "github": "https://github.com/PranavRaskar/HR-Analysis-",
        "demo": "",
    },
    {
        "title": "Global Food Production Trends",
        "description": "Time-series visualization analyzing global food production patterns from 1961 to 2023 using Power BI.",
        "technologies": ["Power BI", "Time Series", "Data Visualization"],
        # UPDATE PROJECT IMAGE: Replace this file inside assets/ and update the image path below.
        "image": "assets/food-production-trends.jpg",
        "github": "https://github.com/PranavRaskar/Global-Food-Production-Trends-and-Analysis-A-Comprehensive-Study-from-1961-to-2023-Using-Power-BI",
        "demo": "",
    },
    # ADD YOUR NEW PROJECT BLOCK HERE (copy the template above)
]

# --------------------------------------------------------------------------
# C. CERTIFICATIONS
# --------------------------------------------------------------------------
# HOW TO ADD A CERTIFICATION:
# 1. Copy one block { ... }, and paste it at the end of the list.
# 2. "name"   -> certificate title
# 3. "issuer" -> organisation that issued it
# 4. "icon"   -> a Font Awesome icon name. Good choices:
#       fa-code, fa-chart-bar, fa-award, fa-database, fa-chart-line,
#       fa-certificate, fa-cloud, fa-brain   (browse: fontawesome.com/icons, free set)
# 5. "link"   -> Google Drive / certificate URL ("" = card is not clickable)
# 6. "image"  -> OPTIONAL. Put a certificate picture inside `assets` and write
#                its path (e.g. "assets/azure-cert.jpg"). If given, it is shown
#                instead of the icon. Use "" to keep the icon.
CERTIFICATIONS = [
    {"name": "Python for Data Science", "issuer": "NPTEL - IIT Madras", "icon": "fa-code",
     "link": "https://drive.google.com/file/d/1QL8tNtkxpk3T3SSE5a_f-RNzgVC-IZNX/view?usp=sharing", "image": ""},
    {"name": "Future Prime Certification", "issuer": "NASSCOM", "icon": "fa-chart-bar",
     "link": "https://epbl-certificates.s3.ap-southeast-1.amazonaws.com/FSP_EL_FY_24-25/11895.pdf", "image": ""},
    {"name": "Azure AI Fundamentals", "issuer": "Microsoft Certified", "icon": "fa-cloud",
     "link": "https://www.credly.com/badges/7ccf59c8-9eee-4bfe-9517-490a69bb4c01/linked_in?t=rvhac9", "image": ""},
    {"name": "Data Analytics Certification", "issuer": "Google Cloud", "icon": "fa-database",
     "link": "https://www.credly.com/badges/eb82c59d-8c55-41b2-ae08-30abb6e8ec05/public_url", "image": ""},
    {"name": "Data & Business Analytics Training", "issuer": "TechTip24", "icon": "fa-award",
     "link": "https://www.linkedin.com/feed/update/urn:li:activity:7370447095952031744/", "image": ""},
    # ADD YOUR NEW CERTIFICATION BLOCK HERE
]

# --------------------------------------------------------------------------
# D. SKILLS
# --------------------------------------------------------------------------
# Each block is one card on the website.
#   "title" -> card heading     "icon" -> Font Awesome icon for the card
#   "items" -> the skill tags.
# HOW TO ADD A SKILL: add "Skill Name", inside the right "items" list.
# HOW TO REMOVE A SKILL: delete it from the list.
# HOW TO ADD A NEW CATEGORY: copy a whole block and paste it below the last one.
SKILLS = [
    {
        "title": "Languages",
        "icon": "fa-code",
        "items": ["Python", "SQL"],
    },
    {
        "title": "Data Analysis",
        "icon": "fa-chart-line",
        "items": ["Data Cleaning", "Data Transformation", "Exploratory Data Analysis", "KPI Reporting", "ETL"],
    },
    {
        "title": "Libraries",
        "icon": "fa-cubes",
        "items": ["NumPy", "Pandas", "Matplotlib", "Seaborn"],
    },
    {
        "title": "BI & Visualization",
        "icon": "fa-chart-bar",
        "items": ["Power BI", "Tableau", "DAX", "Power Query", "Dashboard Development", "Data Visualization"],
    },
    {
        "title": "Databases",
        "icon": "fa-database",
        "items": ["MySQL", "Relational Databases", "SQL Querying"],
    },
    {
        "title": "Tools",
        "icon": "fa-screwdriver-wrench",
        "items": ["Excel", "MySQL Workbench", "Jupyter Notebook", "VS Code", "Google Colab", "GitHub"],
    },
]

# --------------------------------------------------------------------------
# E. EXPERIENCE / INTERNSHIPS
# --------------------------------------------------------------------------
# HOW TO ADD A NEW INTERNSHIP / JOB: copy a block, paste it ABOVE or BELOW the
# others (cards show in list order), then edit:
#   "position"    -> your role            "organisation" -> company name
#   "duration"    -> e.g. "Jun 2026 – Aug 2026"  ("" hides it)
#   "description" -> list of bullet points (one string per bullet)
#   "tools"       -> OPTIONAL list of tools used (shown as tags; [] hides them)
#   "link"        -> OPTIONAL URL (GitHub repo, certificate...). "" hides it.
#   "link_label"  -> text of that link, e.g. "GitHub" or "Certificate"
EXPERIENCE = [
    
{
    "position": "Data Visualization Intern",
    "organisation": "Infosys Springboard",
    "duration": "Aug 6, 2025 – Oct 10, 2025",
    "description": [
        "Collaborated in a 13-member team on a global tourism analytics project, primarily developing Power BI dashboards and sharing progress through weekly review meetings.",
        "Developed a 4-page interactive dashboard analyzing 34.68M passengers (2010–2019), covering overview, holiday impact, economic impact, and Q&A.",
        "Designed KPI cards, charts, treemaps, and Year, Country, and Type slicers to compare passenger trends, destinations, holiday types, and seasonal patterns.",
        "Identified the USA (7.1M) and China (4.1M) as top markets, with a 49% domestic and 51% international split, and North America leading at 35%."
    ],
    "tools": ["Power BI", "Power Query", "Data Visualization"],
    "link": "https://github.com/PranavRaskar/Interactive-Data-Visualization-of-Global-Travel-and-Holidays/tree/main",
    "link_label": "GitHub"
}
,
   
{
    "position": "Data Analytics Trainee",
    "organisation": "AccioJob",
    "duration": "Jun 20, 2026 – Present",
    "description": [
        "Acquired practical knowledge of SQL, Advanced Excel, Python, and Power BI through structured training and hands-on exercises.",
        "Applied data cleaning, data transformation, and exploratory data analysis (EDA) techniques to prepare and analyze real-world datasets.",
        "Developed analytics projects using Excel, SQL, Python, and Power BI to identify trends, analyze business problems, and generate data-driven insights."
    ],
    "tools": ["SQL", "Advanced Excel", "Python", "Power BI"],

}
,
    # ADD YOUR NEW EXPERIENCE BLOCK HERE
]

# --------------------------------------------------------------------------
# F. EDUCATION  (shown inside the "About Me" section)
# --------------------------------------------------------------------------
# HOW TO UPDATE EDUCATION: edit the values. Each line on the site reads:
#     "<degree> in <field> (<duration>)"
# Leave "field" as "" and it reads "<degree> (<duration>)".
# "description" is OPTIONAL extra text ("" hides it).
# To add another: copy a block and paste it at the end.
EDUCATION = [
    {
        "institution": "Dr D.Y. Patil University, Pune, India",
        "degree": "Bachelor of Engineering",
        "field": "Computer Engineering",
        "duration": "2022 – 2026",
        "description": "",
    },
    {
        "institution": "INTI International University, Nilai, Malaysia",
        "degree": "Student Mobility Program",
        "field": "",
        "duration": "Aug 2025 – Dec 2025",
        "description": "Gained international academic exposure and collaborated with students from different cultural backgrounds, strengthening teamwork and communication.",
    },
]

# --------------------------------------------------------------------------
# G. ACHIEVEMENTS
# --------------------------------------------------------------------------
# HOW TO ADD AN ACHIEVEMENT: copy a block, paste it at the end, then edit.
#   "emoji" -> any emoji shown on the left     "year" -> OPTIONAL ("" hides it)
#   "link"  -> OPTIONAL certificate URL (adds a "View Certificate" link)
ACHIEVEMENTS = [
    {
        "emoji": "🥇",
        "title": "1st Prize - AccioJob Data Analytics Hackathon, Pune",
        "description": "Awarded for the Zipto Dark Store Analysis project",
        "year": "",
        "link": "https://drive.google.com/file/d/1D6Y5VE_-mvlMiWxQXlc1a1KRuchnQQOL/view?usp=sharing",
    },
    {
        "emoji": "🥈",
        "title": "2nd Prize - NASA Space Apps Challenge PCMC 2024",
        "description": "Team Exo-Explore - Recognized for innovative exoplanet exploration project",
        "year": "",
        "link": "https://drive.google.com/file/d/1s0SseT-hQGbl5HB8Nk-m_idodhbtMI3E/view?usp=sharing",
    },
    {
        "emoji": "🌍",
        "title": "Shortlisted for Global-Level Recognition",
        "description": "Selected for international recognition in exoplanet exploration research",
        "year": "",
        "link": "",
    },
    {
        "emoji": "🎯",
        "title": "End-to-End Analytics Projects",
        "description": "Built analytics projects spanning SQL, Excel, Power BI and Streamlit dashboards",
        "year": "",
        "link": "",
    },
    # ADD YOUR NEW ACHIEVEMENT BLOCK HERE
]

# --------------------------------------------------------------------------
# NAVIGATION  (label shown, section id). Only change if you add/remove sections.
# --------------------------------------------------------------------------
NAV_ITEMS = [
    ("Home", "home"), ("About", "about"), ("Skills", "skills"),
    ("Experience", "experience"), ("Projects", "projects"),
    ("Certifications", "certifications"), ("Achievements", "achievements"),
    ("Contact", "contact"),
]

# ==========================================================================
# PART 2 - RENDERING CODE (no need to edit below this line)
# ==========================================================================

BASE_DIR = Path(__file__).parent

st.set_page_config(page_title=PAGE_TITLE, page_icon="📊", layout="wide",
                   initial_sidebar_state="collapsed")


# ---------------------------- helpers -------------------------------------

def h(markup: str) -> str:
    """Collapse HTML to one line so Streamlit's markdown never treats it as code."""
    return "".join(line.strip() for line in markup.splitlines())


def e(text) -> str:
    """Escape text for safe HTML output."""
    return escape(str(text), quote=True)


@st.cache_data(show_spinner=False)
def image_uri(path: str, max_w: int = 0):
    """Return a data-URI for a local image (or the URL itself). None if missing.
    max_w > 0 shrinks big images first (needs Pillow, which Streamlit installs) so
    the page stays light; if anything goes wrong the original file is used."""
    if not path:
        return None
    if path.startswith(("http://", "https://")):
        return path
    file = BASE_DIR / path
    if not file.is_file():
        return None
    data, mime = file.read_bytes(), mimetypes.guess_type(file.name)[0] or "image/jpeg"
    if max_w:
        try:
            from io import BytesIO
            from PIL import Image
            img = Image.open(BytesIO(data))
            if img.width > max_w:
                img = img.convert("RGB").resize((max_w, round(img.height * max_w / img.width)), Image.LANCZOS)
                buf = BytesIO()
                img.save(buf, "JPEG", quality=84, optimize=True)
                data, mime = buf.getvalue(), "image/jpeg"
        except Exception:  # noqa: BLE001 - fall back to the untouched file
            pass
    return f"data:{mime};base64,{base64.b64encode(data).decode()}"


def load_css() -> None:
    css = (BASE_DIR / "styles" / "style.css").read_text(encoding="utf-8")
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def ext_link(url: str, inner: str, cls: str) -> str:
    return (f'<a href="{e(url)}" class="{cls}" target="_blank" '
            f'rel="noopener noreferrer">{inner}</a>')


def tags(items, extra_cls="") -> str:
    return "".join(f'<span class="tag {extra_cls}">{e(t)}</span>' for t in items)


def section_head(key: str) -> str:
    """Numbered eyebrow + big heading (last word in gradient) + sub-text, from SECTION_TEXT."""
    eyebrow, title, sub = SECTION_TEXT[key]
    num = list(SECTION_TEXT).index(key) + 1
    first, _, last = title.rpartition(" ")
    title_html = f'{e(first)} <span class="grad">{e(last)}</span>' if first else f'<span class="grad">{e(last)}</span>'
    sub_html = f'<p class="section-sub">{e(sub)}</p>' if sub else ""
    return (f'<div class="section-head"><span class="eyebrow"><b>{num:02d}</b>{e(eyebrow)}</span>'
            f'<h2 class="section-title">{title_html}</h2>{sub_html}</div>')


def missing_box(label: str, path: str) -> str:
    """Clear on-page message shown instead of an image when the file is missing."""
    return (f'<div class="img-missing"><i class="fas fa-image"></i>'
            f'<span>{e(label)}<small>Add the file: {e(path or "(no path set)")}</small></span></div>')


def social_buttons() -> str:
    return (ext_link(LINKEDIN_URL, '<i class="fab fa-linkedin-in"></i>', "icon-btn")
            + ext_link(GITHUB_URL, '<i class="fab fa-github"></i>', "icon-btn")
            + f'<a href="mailto:{e(EMAIL)}" class="icon-btn"><i class="fas fa-envelope"></i></a>')


# ---------------------------- navigation + hero ---------------------------

def render_nav() -> None:
    links = "".join(f'<a href="#{i}" class="nav-link">{e(l)}</a>' for l, i in NAV_ITEMS)
    st.markdown(h(f"""
    <div class="bg-fx" aria-hidden="true"><i class="blob b1"></i><i class="blob b2"></i><i class="blob b3"></i><i class="grid"></i></div>
    <div class="scroll-progress" aria-hidden="true"></div>
    <header class="nav"><div class="nav-inner">
      <a href="#home" class="nav-brand"><span class="logo">{e(NAV_LOGO)}</span>
        <span class="brand-text"><strong>{e(NAME)}</strong><small>{e(NAV_TAGLINE)}</small></span></a>
      <nav class="nav-links">{links}</nav>
      {ext_link(RESUME_URL, '<i class="fas fa-download"></i> Resume', "btn btn-primary btn-sm nav-cta")}
      <details class="nav-mobile"><summary aria-label="Menu"><i class="fas fa-bars"></i></summary>
        <div class="nav-drop">{links}{ext_link(RESUME_URL, '<i class="fas fa-download"></i> Resume', "btn btn-primary btn-sm")}</div>
      </details>
    </div></header>
    """), unsafe_allow_html=True)


def render_hero() -> None:
    first, _, rest = NAME.partition(" ")
    words = HERO_WORDS or ["insights"]
    rotor = "".join(f"<span>{e(w)}</span>" for w in words + words[:1])
    photo = image_uri(PROFILE_IMAGE, 900)
    img = (f'<img src="{photo}" alt="{e(NAME)}">' if photo
           else missing_box("Profile photo not found", PROFILE_IMAGE))
    chips = (f'<div class="chip c1"><i class="fas fa-chart-line"></i><div><b>{e(NAV_TAGLINE)}</b><span>{e(LOCATION)}</span></div></div>'
             '<div class="chip c2">' + "".join(f"<em>{e(s)}</em>" for s in HERO_SKILLS[:4]) + "</div>"
             '<div class="chip c3"><i class="dot"></i><span>Open to data &amp; business analyst roles</span></div>')
    skills = "".join(f'<span class="tag">{e(s)}</span>' for s in HERO_SKILLS)
    st.markdown(h(f"""
    <section id="home" class="hero"><div class="container hero-grid">
      <div class="hero-copy">
        <span class="hero-badge"><i class="dot"></i>{e(HERO_BADGE)}</span>
        <h1 class="hero-name"><span class="n1">{e(first)}</span> <span class="n2 grad-anim">{e(rest)}</span></h1>
        <p class="hero-role">{e(PROFESSIONAL_TITLE)}</p>
        <p class="hero-rotor">I turn raw data into <span class="rotor" style="--n:{len(words)}"><span class="rotor-track">{rotor}</span></span></p>
        <p class="hero-intro">{e(SHORT_INTRO)}</p>
        <div class="hero-cta">
          <a href="#projects" class="btn btn-primary">View Projects <i class="fas fa-arrow-right"></i></a>
          {ext_link(RESUME_URL, '<i class="fas fa-download"></i> Download Resume', "btn btn-glass")}
          <a href="#contact" class="btn btn-ghost">Contact Me</a>
        </div>
        <div class="hero-foot"><div class="hero-tags">{skills}</div><div class="social-icons">{social_buttons()}</div></div>
      </div>
      <div class="hero-visual">
        <div class="orbit o1"></div><div class="orbit o2"></div>
        <div class="portrait"><div class="portrait-ring"></div><div class="portrait-img">{img}</div></div>
        {chips}
      </div>
      <a href="#about" class="scroll-cue" aria-label="Scroll down"><i class="fas fa-chevron-down"></i></a>
    </div></section>
    """), unsafe_allow_html=True)


def render_marquee() -> None:
    seen, items = set(), []
    for s in HERO_SKILLS + [i for c in SKILLS for i in c["items"]]:
        if s.lower() not in seen:
            seen.add(s.lower())
            items.append(s)
    row = "".join(f"<span>{e(s)}</span><i></i>" for s in items)
    st.markdown(f'<div class="marquee" aria-hidden="true"><div class="marquee-track">{row}{row}</div></div>',
                unsafe_allow_html=True)


def render_stats() -> None:
    """Overall-profile strip, counted from the config lists (nothing typed in by hand)."""
    n_skills = sum(len(c["items"]) for c in SKILLS)
    items = [("fa-diagram-project", len(PROJECTS), "Analytics projects", "Built end to end with real datasets"),
             ("fa-screwdriver-wrench", n_skills, "Skills & tools", f"Across {len(SKILLS)} areas of the data stack"),
             ("fa-briefcase", len(EXPERIENCE), "Internship & training", "Hands-on, project-based experience"),
             ("fa-certificate", len(CERTIFICATIONS), "Certifications", "Courses and verified credentials")]
    cards = "".join(f'<div class="stat glass"><span class="stat-icon"><i class="fas {i}"></i></span>'
                    f'<b class="grad">{n}</b><strong>{e(t)}</strong><span>{e(sub)}</span></div>' for i, n, t, sub in items)
    st.markdown(f'<section class="stats"><div class="container"><div class="stats-grid">{cards}</div></div></section>',
                unsafe_allow_html=True)


# ---------------------------- about / skills / experience -----------------

def render_about() -> None:
    paras = "".join(f"<p>{e(p)}</p>" for p in ABOUT_ME)
    photo = image_uri(PROFILE_IMAGE, 900)
    img = (f'<img src="{photo}" alt="{e(NAME)}" class="profile-image">' if photo
           else missing_box("Profile photo not found", PROFILE_IMAGE))
    edu = "".join(h(f"""
      <div class="edu-item"><i class="fas fa-graduation-cap"></i><div>
        <h3>{e(x["degree"])}{(" - " + e(x["field"])) if x.get("field") else ""}</h3>
        <p class="edu-inst">{e(x["institution"])}</p><p class="edu-date">{e(x["duration"])}</p>
        {('<p class="edu-extra">' + e(x["description"]) + '</p>') if x.get("description") else ""}
      </div></div>""") for x in EDUCATION)
    arrow = '<i class="fas fa-arrow-up-right-from-square go"></i>'
    gh = ext_link(LINKEDIN_URL, f'<i class="fab fa-linkedin"></i><span>LinkedIn<small>Connect with me</small></span>{arrow}', "bento-link li glass")
    if SHOW_GITHUB_CARD:
        gh += ext_link(GITHUB_URL, f'<i class="fab fa-github"></i><span>GitHub<small>See my code</small></span>{arrow}', "bento-link gh glass")
    gh = f'<div class="bento-links">{gh}</div>'
    st.markdown(h(f"""
    <section id="about" class="section"><div class="container">{section_head("about")}
      <div class="bento">
        <div class="bento-photo glass">{img}<span class="loc-chip"><i class="fas fa-location-dot"></i>{e(LOCATION)}</span></div>
        <div class="bento-bio glass"><span class="mini-label">Who I am</span><div class="about-text">{paras}</div>
          <div class="bio-actions">{ext_link(RESUME_URL, '<i class="fas fa-download"></i> Resume', "btn btn-primary btn-sm")}<a href="#contact" class="btn btn-glass btn-sm">Let's talk</a></div></div>
        <div class="bento-edu glass"><span class="mini-label">Education</span>{edu}</div>
        {gh}
      </div>
    </div></section>
    """), unsafe_allow_html=True)


def render_skills() -> None:
    cards = "".join(h(f"""
      <div class="skill-card glass">
        <i class="fas {e(c['icon'])} watermark"></i>
        <div class="skill-header"><span class="skill-icon"><i class="fas {e(c['icon'])}"></i></span>
          <div><h3>{e(c['title'])}</h3><small>{len(c['items'])} skills</small></div></div>
        <div class="tags">{tags(c['items'])}</div>
      </div>""") for c in SKILLS)
    st.markdown(f'<section id="skills" class="section"><div class="container">{section_head("skills")}'
                f'<div class="skills-grid">{cards}</div></div></section>', unsafe_allow_html=True)


def render_experience() -> None:
    items = ""
    for x in EXPERIENCE:
        bullets = "".join(f"<li>{e(b)}</li>" for b in x.get("description", []))
        tools = f'<div class="tags">{tags(x["tools"])}</div>' if x.get("tools") else ""
        link = (ext_link(x["link"], f'{e(x.get("link_label") or "View")} <i class="fas fa-arrow-up-right-from-square"></i>', "text-link")
                if x.get("link") else "")
        items += h(f"""
        <div class="tl-item"><div class="tl-date"><span>{e(x['duration'])}</span></div><i class="tl-dot"></i>
          <div class="tl-card glass"><h3>{e(x['position'])}</h3>
            <p class="company"><i class="fas fa-building"></i>{e(x['organisation'])}</p>
            <ul>{bullets}</ul>{tools}{link}</div></div>""")
    st.markdown(f'<section id="experience" class="section"><div class="container">{section_head("experience")}'
                f'<div class="timeline">{items}</div></div></section>', unsafe_allow_html=True)


# ---------------------------- projects ------------------------------------

def project_card(p: dict, featured: bool = False) -> str:
    uri = image_uri(p.get("image", ""), 1100)
    img = f'<img src="{uri}" alt="{e(p["title"])} thumbnail">' if uri else missing_box("Project image not found", p.get("image", ""))
    badge = f'<span class="award"><i class="fas fa-trophy"></i>{e(p["achievement"])}</span>' if p.get("achievement") else ""
    btns = ""
    if p.get("demo"):
        btns += ext_link(p["demo"], '<i class="fas fa-arrow-up-right-from-square"></i> Live Demo', "btn btn-primary btn-sm")
    if p.get("github"):
        btns += ext_link(p["github"], '<i class="fab fa-github"></i> GitHub', "btn btn-glass btn-sm")
    extra = ""
    if featured:
        for label, key in (("Business problem", "business_problem"), ("Analysis", "analysis"), ("Key finding", "key_findings")):
            if p.get(key):
                extra += f'<div class="p-fact"><b>{label}</b><span>{e(p[key])}</span></div>'
        extra = f'<div class="p-facts">{extra}</div>' if extra else ""
    cls = "project-card featured" if featured else "project-card"
    return h(f"""
    <article class="{cls}"><div class="project-media">{img}{badge if not featured else ''}</div>
      <div class="project-content">{badge if featured else ''}<h3>{e(p['title'])}</h3>
        <p class="project-desc">{e(p['description'])}</p>{extra}
        <div class="tags">{tags(p.get('technologies', []))}</div><div class="project-btns">{btns}</div></div></article>""")


def _filter_options() -> list:
    """'All' plus every technology that appears in at least 2 projects (config-driven)."""
    count = {}
    for p in PROJECTS:
        for t in p.get("technologies", []):
            count[t] = count.get(t, 0) + 1
    return ["All"] + [t for t, n in sorted(count.items(), key=lambda kv: (-kv[1], kv[0])) if n >= 2]


def render_projects() -> None:
    st.markdown(f'<section id="projects" class="section proj-head"><div class="container">{section_head("projects")}'
                f'<p class="filter-hint"><i class="fas fa-filter"></i> Filter by tool</p></div></section>',
                unsafe_allow_html=True)
    with st.container(key="proj_filter"):
        choice = st.radio("Filter projects", _filter_options(), horizontal=True,
                          label_visibility="collapsed", key="proj_filter_sel")
    shown = [p for p in PROJECTS if choice == "All" or choice in p.get("technologies", [])]
    feat = [p for p in shown if p.get("featured")]
    rest = [p for p in shown if not p.get("featured")]
    html_ = "".join(project_card(p, True) for p in feat)
    cards = "".join(project_card(p) for p in rest)
    if SHOW_GITHUB_CARD and choice == "All":
        cards += h(f"""
        <article class="project-card cta"><i class="fab fa-github"></i><h3>More on GitHub</h3>
          <p>Explore all repositories, notebooks and dashboards.</p>
          {ext_link(GITHUB_URL, 'Visit GitHub <i class="fas fa-arrow-right"></i>', "btn btn-primary btn-sm")}</article>""")
    if not shown:
        cards = '<p class="empty">No projects match this filter.</p>'
    st.markdown(f'<div class="container proj-body">{html_}<div class="projects-grid">{cards}</div></div>',
                unsafe_allow_html=True)


# ---------------------------- certifications / achievements ----------------

def render_certifications() -> None:
    cards = ""
    for i, c in enumerate(CERTIFICATIONS, 1):
        uri = image_uri(c.get("image", ""), 300)
        icon = (f'<img src="{uri}" alt="">' if uri else f'<i class="fas {e(c["icon"])}"></i>')
        inner = h(f"""<span class="cert-num">{i:02d}</span><div class="cert-icon">{icon}</div>
            <div class="cert-content"><h3>{e(c['name'])}</h3><p>{e(c['issuer'])}</p></div>
            <i class="fas fa-arrow-up-right-from-square cert-go"></i>""")
        cards += (ext_link(c["link"], inner, "cert-card glass") if c.get("link")
                  else f'<div class="cert-card glass cert-static">{inner}</div>')
    st.markdown(f'<section id="certifications" class="section"><div class="container">{section_head("certifications")}'
                f'<div class="cert-grid">{cards}</div></div></section>', unsafe_allow_html=True)


def render_achievements() -> None:
    cards = ""
    for i, a in enumerate(ACHIEVEMENTS):
        year = f'<span class="a-year">{e(a["year"])}</span>' if a.get("year") else ""
        link = (ext_link(a["link"], 'View Certificate <i class="fas fa-arrow-up-right-from-square"></i>', "text-link")
                if a.get("link") else "")
        cards += h(f"""
        <div class="achievement-card glass{' gold' if i == 0 else ''}"><span class="a-emoji">{e(a['emoji'])}</span>
          <div class="achievement-content">{year}<h3>{e(a['title'])}</h3><p>{e(a['description'])}</p>{link}</div></div>""")
    st.markdown(f'<section id="achievements" class="section"><div class="container">{section_head("achievements")}'
                f'<div class="ach-grid">{cards}</div></div></section>', unsafe_allow_html=True)


# ---------------------------- contact -------------------------------------

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def send_to_formspree(name: str, email: str, message: str):
    """POST to Formspree. Returns (ok, error_text). Never fakes success."""
    try:
        r = requests.post(
            FORMSPREE_ENDPOINT,
            json={"name": name, "email": email, "message": message},
            headers={"Accept": "application/json"},
            timeout=15,
        )
        if r.ok:
            return True, ""
        try:
            detail = "; ".join(x.get("message", "") for x in r.json().get("errors", []))
        except ValueError:
            detail = ""
        return False, detail or f"Formspree returned HTTP {r.status_code}."
    except requests.RequestException as exc:
        return False, str(exc)


def status_box(kind: str, text: str) -> None:
    st.markdown(f'<div class="form-status {kind}">{e(text)}</div>', unsafe_allow_html=True)


def contact_info_html() -> str:
    return h(f"""
    <div class="contact-info">
      <p class="contact-lead">Open to data analyst and business analyst opportunities. Send a message or reach me directly.</p>
      <a href="mailto:{e(EMAIL)}" class="big-mail">{e(EMAIL)}<i class="fas fa-arrow-right"></i></a>
      <div class="contact-items">
        <a href="tel:{e(PHONE_LINK)}" class="contact-item"><span class="contact-icon"><i class="fas fa-phone"></i></span><span>{e(PHONE)}</span></a>
        <div class="contact-item"><span class="contact-icon"><i class="fas fa-location-dot"></i></span><span>{e(LOCATION)}</span></div>
      </div>
      <div class="social-icons">{social_buttons()}</div>
    </div>
    """)


def render_contact() -> None:
    st.markdown(f'<section id="contact" class="section contact-head"><div class="container">{section_head("contact")}</div></section>',
                unsafe_allow_html=True)

    st.session_state.setdefault("form_n", 0)
    st.session_state.setdefault("form_flash", None)

    with st.container(key="contact_area"):
        left, right = st.columns([5, 6], gap="large")

        with left:
            st.markdown(contact_info_html(), unsafe_allow_html=True)

        with right:
            n = st.session_state.form_n
            with st.form(f"contact_form_{n}", border=True):
                st.markdown('<h3 class="form-title">Send a Message</h3>'
                            '<p class="form-subtitle">I\'ll receive your message directly via email</p>',
                            unsafe_allow_html=True)
                name = st.text_input("Name", placeholder="Your Name", key=f"name_{n}",
                                     label_visibility="collapsed")
                email = st.text_input("Email", placeholder="Your Email", key=f"email_{n}",
                                      label_visibility="collapsed")
                message = st.text_area("Message", placeholder="Your Message", height=160,
                                       key=f"message_{n}", label_visibility="collapsed")
                flash = st.session_state.form_flash
                if flash:
                    status_box("success", flash)
                    st.session_state.form_flash = None
                submitted = st.form_submit_button("Send Message", use_container_width=True)

                if submitted:
                    name_s, email_s, msg_s = name.strip(), email.strip(), message.strip()
                    if not (name_s and email_s and msg_s):
                        status_box("error", "✗ Please fill in your name, email and message.")
                    elif not EMAIL_RE.match(email_s):
                        status_box("error", "✗ Please enter a valid email address.")
                    else:
                        with st.spinner("Sending..."):
                            ok, err = send_to_formspree(name_s, email_s, msg_s)
                        if ok:
                            # New widget keys => the form comes back empty.
                            st.session_state.form_n += 1
                            st.session_state.form_flash = "✓ Message sent successfully! I'll get back to you soon."
                            st.rerun()
                        else:
                            status_box("error", "✗ Failed to send message. Please try again or email me directly."
                                                + (f" ({err})" if err else ""))
                st.markdown('<div class="form-footer"><p><strong>Powered by Formspree</strong> - '
                            'Messages are delivered directly to my inbox</p></div>',
                            unsafe_allow_html=True)


def render_footer() -> None:
    links = "".join(f'<a href="#{i}">{e(l)}</a>' for l, i in NAV_ITEMS)
    st.markdown(h(f"""
    <footer class="footer"><div class="container">
      <div class="footer-big" aria-hidden="true">{e(NAME)}</div>
      <div class="footer-top"><div class="footer-links">{links}</div><div class="social-icons">{social_buttons()}</div></div>
      <div class="footer-bottom"><p>{e(FOOTER_TEXT)}</p>
        <a href="#home" class="back-to-top">Back to Top <i class="fas fa-arrow-up"></i></a></div>
    </div></footer>
    """), unsafe_allow_html=True)


# ---------------------------- page ----------------------------------------

load_css()
render_nav()
render_hero()
render_marquee()
render_stats()
render_about()
render_skills()
render_experience()
render_projects()
render_certifications()
render_achievements()
render_contact()
render_footer()
