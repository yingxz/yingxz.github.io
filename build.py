"""Build the pages of yingxz.github.io.

How to update the site:
  1. Edit the page content in content/<page>.html (plain HTML, one file per tab).
  2. Run:  python3 build.py
  3. Commit and push the regenerated *.html files.

Shared parts (top tab bar, footer, <head> tags) live in this file, so every
page stays consistent. Styles: assets/css/site.css (loaded after the theme's
main.css, whose grid and image classes the content still uses).
"""
import hashlib
import json
from datetime import date
from pathlib import Path

from projects import PROJECTS, THEMES
from pubs import GROUPS, PUBS, ROLES

ROOT = Path(__file__).parent
SITE = "https://yingxz.github.io/"
NAME = "Yingxiao Zhang"
ROLE = "ASP Postdoctoral Fellow"
ORG = "NSF National Center for Atmospheric Research"
SCHOLAR = "https://scholar.google.com/citations?user=Y5FB3sIAAAAJ"
LINKEDIN = "https://www.linkedin.com/in/yingxzatmos"
DESC = (f"{NAME}, {ROLE} at {ORG}. Pollen, biosphere-atmosphere interaction, "
        "and bridging energy and climate.")

# (file, tab label, page title, intro line shown under the title)
PAGES = [
    ("index.html", "Home", None, None),
    ("research.html", "Research", "Research",
     "Pollen and bioaerosols across scales: emissions, transport, clouds, climate and health."),
    ("publications.html", "Publications", "Publications",
     "Journal articles, book chapters and work in progress."),
    ("news.html", "In the News", "In the News",
     "My research on pollen and climate has been covered by 50+ news outlets."),
    ("outreach.html", "Outreach", "Outreach",
     "Science communication, policy engagement and community building."),
    ("cv.html", "CV", "Curriculum Vitae",
     "ASP Postdoctoral Fellow, NSF NCAR · Ph.D., University of Michigan."),
]

# Background image for each page's title band (photos or generated artwork in images/banners/).
BANNERS = {
    "research.html": "images/banners/research.svg",
    "publications.html": "images/banners/publications.svg",
    "news.html": "images/web/news_banner.webp",
    "outreach.html": "images/web/outreach_banner.webp",
    "cv.html": "images/banners/cv.svg",
}
# Where to anchor photo crops (CSS background-position), so faces stay in view.
BANNER_POS = {"news.html": "center 30%", "outreach.html": "center 28%"}


def ver(path):
    """Short content hash so browsers fetch a fresh copy after each change."""
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()[:8]


CSS = f"assets/css/main.css?v={ver('assets/css/main.css')}"
SITE_CSS = f"assets/css/site.css?v={ver('assets/css/site.css')}"


def head(filename, title):
    full = f"{title} · {NAME}" if title else f"{NAME} · Pollen, Climate &amp; Atmospheric Science"
    url = SITE + ("" if filename == "index.html" else filename)
    ld = ""
    if filename == "index.html":
        ld = '<script type="application/ld+json">' + json.dumps({
            "@context": "https://schema.org", "@type": "Person", "name": NAME,
            "alternateName": "张樱潇", "url": SITE,
            "image": SITE + "images/web/Headshot_Zhang.webp", "jobTitle": ROLE,
            "affiliation": {"@type": "ResearchOrganization", "name": ORG},
            "alumniOf": ["University of Michigan", "Nanjing University"],
            "knowsAbout": ["Pollen", "Bioaerosols", "Biosphere-atmosphere interaction",
                           "Aerosol-cloud interaction", "Climate modeling", "Energy and climate"],
            "sameAs": [SCHOLAR, LINKEDIN],
        }, ensure_ascii=False) + "</script>\n"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{full}</title>
<meta name="description" content="{DESC}" />
<link rel="canonical" href="{url}" />
<link rel="icon" href="images/favicon.svg" type="image/svg+xml" />
<meta name="theme-color" content="#222729" />
<meta property="og:type" content="website" />
<meta property="og:url" content="{url}" />
<meta property="og:title" content="{full}" />
<meta property="og:description" content="{DESC}" />
<meta property="og:image" content="{SITE}images/og.jpg" />
<meta property="og:image:width" content="1200" /><meta property="og:image:height" content="630" />
<meta name="twitter:card" content="summary_large_image" />
{ld}<link rel="stylesheet" href="{CSS}" />
<link rel="stylesheet" href="assets/css/academicons.min.css" />
<link rel="stylesheet" href="{SITE_CSS}" />
</head>
<body>
<a class="skip" href="#content">Skip to content</a>
"""


def topbar(current):
    active = ' class="active" aria-current="page"'
    tabs = "".join(
        f'<a href="{f}"{active if f == current else ""}>{label}</a>'
        for f, label, _, _ in PAGES
    )
    return f"""<header class="topbar">
  <div class="bar">
    <a class="brand" href="index.html"><img src="images/web/IMG_4952.webp" alt="" width="36" height="36" />{NAME}</a>
    <input type="checkbox" id="navtoggle" class="navtoggle" aria-label="Open menu" />
    <label for="navtoggle" class="burger" aria-hidden="true"><span></span><span></span><span></span></label>
    <nav aria-label="Main">{tabs}</nav>
  </div>
</header>
"""


HERO = f"""<section class="hero">
  <div class="bar">
    <p class="eyebrow">Energy &amp; Climate · Biosphere &amp; Atmosphere</p>
    <h1>{NAME}</h1>
    <p class="lead">{ROLE} at NSF NCAR. I study how pollen and other biological particles interact with climate, clouds and public health, and I work to connect climate science with energy decision-makers.</p>
    <ul class="hero-links">
      <li><a href="research.html">Research</a></li>
      <li><a href="publications.html">Publications</a></li>
      <li><a href="cv.html">CV</a></li>
      <li><a href="{SCHOLAR}" target="_blank" rel="noopener">Google Scholar</a></li>
      <li><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a></li>
    </ul>
  </div>
</section>
"""


def page_title(filename, title, intro):
    sub = f'\n    <p>{intro}</p>' if intro else ""
    bg = BANNERS.get(filename)
    style = ""
    if bg:
        pos = BANNER_POS.get(filename, "right center")
        style = f' style="background-image: url(\'{bg}?v={ver(bg)}\'); background-position: {pos};"'
    cls = "pagetitle has-bg" if bg else "pagetitle"
    cls += " pt-" + filename.replace(".html", "")
    if filename in BANNER_POS:
        cls += " has-photo"
        style = f' style="background-image: url(\'{bg}?v={ver(bg)}\');"'
    return f"""<section class="{cls}"{style}>
  <div class="bar">
    <h1>{title}</h1>{sub}
  </div>
</section>
"""


FOOTER = f"""<footer class="site">
  <div class="bar">
    <div>
      <div class="fname">{NAME}</div>
      <div class="frole">{ROLE} · {ORG}</div>
    </div>
    <ul class="ficons">
      <li><a href="cv.html#contact" class="icon solid fa-envelope" aria-label="Contact"></a></li>
      <li><a href="{SCHOLAR}" class="ai ai-google-scholar" target="_blank" rel="noopener" aria-label="Google Scholar"></a></li>
      <li><a href="{LINKEDIN}" class="icon brands fa-linkedin" target="_blank" rel="noopener" aria-label="LinkedIn"></a></li>
    </ul>
  </div>
  <div class="bar fine">&copy; {date.today().year} {NAME} · Theme based on <a href="https://html5up.net" target="_blank" rel="noopener">HTML5 UP</a></div>
</footer>
</body>
</html>
"""


def ext_link(href, label):
    return f'<a class="mini" href="{href}" target="_blank" rel="noopener">{label} ↗</a>'


def project_cards():
    """Filter buttons plus one box per project (data in projects.py)."""
    counts = {k: sum(k in p["themes"] for p in PROJECTS) for k in THEMES}
    chips = [f'<button class="chip" data-f="all" aria-pressed="true">All<span class="n">{len(PROJECTS)}</span></button>']
    chips += [f'<button class="chip" data-f="{k}" aria-pressed="false">{v}<span class="n">{counts[k]}</span></button>'
              for k, v in THEMES.items() if counts[k]]
    cards = []
    for p in PROJECTS:
        tags = "".join(f'<span class="tag t-{t}">{THEMES[t]}</span>' for t in p["themes"])
        pubs = "".join(
            f'<li>{c}{" " + ext_link(u, "Paper") if u else ""}</li>' for c, u in p["pubs"])
        pubs = f'<ul class="pubs">{pubs}</ul>' if pubs else ""
        img = f'images/web/{p["image"]}'
        cards.append(f"""<article class="proj" data-tags="{' '.join(p['themes'])}">
  <a class="thumb" href="{img}" target="_blank" rel="noopener" title="Open full-size figure"><img src="{img}" alt="{p['alt']}" loading="lazy" decoding="async" width="{p['w']}" height="{p['h']}" /></a>
  <div class="body">
    <div class="tags">{tags}</div>
    <h3>{p['title']}</h3>
    <p class="cap">{p['caption']}</p>
    <p class="subt">{p['text']}</p>
    <div class="status">{p['status']}</div>
    {pubs}
  </div>
</article>""")
    return (f'<div class="chips" role="group" aria-label="Filter projects by theme">{"".join(chips)}</div>\n'
            f'<div id="projects" class="proj-grid">\n' + "\n".join(cards) + "\n</div>\n" + FILTER_JS)


FILTER_JS = """<script>
(function(){
  var bar=document.querySelector('.chips'); if(!bar) return;
  function apply(f){
    bar.querySelectorAll('.chip').forEach(function(c){c.setAttribute('aria-pressed', c.dataset.f===f);});
    document.querySelectorAll('[data-tags]').forEach(function(p){
      p.hidden = !(f==='all' || p.dataset.tags.split(' ').indexOf(f)>-1);
    });
    document.querySelectorAll('.pubgroup').forEach(function(g){
      g.hidden = !g.querySelector('li:not([hidden])');
    });
  }
  bar.addEventListener('click',function(e){var b=e.target.closest('.chip'); if(b){apply(b.dataset.f); history.replaceState(null,'',b.dataset.f==='all'?location.pathname:'#'+b.dataset.f);}});
  var h=location.hash.slice(1); if(h && bar.querySelector('[data-f="'+h+'"]')) apply(h);
})();
</script>
"""


def publication_list():
    """Filter buttons plus publications grouped by status/year (data in pubs.py)."""
    lead = [p for p in PUBS if p["role"]]
    counts = {k: sum(p["role"] == k for p in PUBS) for k in ROLES}
    chips = [f'<button class="chip" data-f="all" aria-pressed="true">All<span class="n">{len(PUBS)}</span></button>',
             f'<button class="chip" data-f="lead" aria-pressed="false">First, co-first &amp; co-corresponding<span class="n">{len(lead)}</span></button>']
    chips += [f'<button class="chip" data-f="{k}" aria-pressed="false">{v}<span class="n">{counts[k]}</span></button>'
              for k, v in ROLES.items() if counts[k]]
    out = []
    for g in GROUPS:
        items = [p for p in PUBS if p["group"] == g]
        if not items:
            continue
        lis = []
        for p in items:
            tags = "all" + (f" lead {p['role']}" if p["role"] else "")
            badge = f'<span class="badge b-{p["role"]}">{ROLES[p["role"]]}</span>' if p["role"] else ""
            title = (f'<a href="{p["link"]}" target="_blank" rel="noopener">{p["title"]}</a>' if p["link"] else p["title"])
            note = f' · <span class="note">{p["note"]}</span>' if p.get("note") else ""
            status = {"Accepted": "Accepted", "Under review & preprints": "Under review",
                      "In preparation": "In preparation"}.get(p["group"], "")
            act = (ext_link(p["link"], p.get("linklabel", "Paper")) if p["link"]
                   else f'<span class="status-pill">{status}</span>' if status else "")
            lis.append(f"""<li class="{('is-lead r-' + p['role']) if p['role'] else ''}" data-tags="{tags}"><div>
  <div class="title">{title}{badge}</div>
  <div class="meta">{p['authors']}</div>
  <div class="venue">{p['venue']}{note}</div>
</div><div class="acts">{act}</div></li>""")
        out.append(f'<div class="pubgroup"><h3 class="year">{g}</h3>\n<ul class="publist">\n' + "\n".join(lis) + "\n</ul></div>")
    return (f'<div class="chips" role="group" aria-label="Filter publications by authorship">{"".join(chips)}</div>\n'
            + "\n".join(out) + "\n" + FILTER_JS)


def build():
    for filename, _, title, intro in PAGES:
        body = (ROOT / "content" / filename.replace("index.html", "home.html")).read_text(encoding="utf-8")
        body = body.replace("<!-- PROJECTS -->", project_cards())
        body = body.replace("<!-- PUBLICATIONS -->", publication_list())
        body = body.replace("<!-- GLANCE -->", (ROOT / "content" / "glance.svg").read_text(encoding="utf-8"))
        top = HERO if filename == "index.html" else page_title(filename, title, intro)
        html = (head(filename, title) + topbar(filename) + '<main id="content">\n' + top
                + '<div class="page">\n<div class="bar">\n' + body + "</div>\n</div>\n</main>\n" + FOOTER)
        (ROOT / filename).write_text(html, encoding="utf-8")
        print("built", filename)

    urls = "\n".join(
        f"  <url><loc>{SITE}{'' if f == 'index.html' else f}</loc><lastmod>{date.today()}</lastmod></url>"
        for f, *_ in PAGES)
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "\n</urlset>\n",
        encoding="utf-8")
    print("built sitemap.xml")


if __name__ == "__main__":
    build()
