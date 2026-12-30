#!/usr/bin/env python3
"""Builds public/ from src/.

    python3 build.py          write the pages
    python3 build.py --check  fail if public/ is not up to date
    python3 build.py --watch  rebuild every time a file in src/ is saved

Texts and data: src/content.json. Icons: src/icons/. Language switch: src/i18n.js.
Do not edit the generated files by hand: the next build overwrites them.
"""
import json
import subprocess
import sys
import time
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC, OUT = ROOT / "src", ROOT / "public"
C = json.loads((SRC / "content.json").read_text(encoding="utf-8"))
SITE, NAME, SHORT = C["site"], C["name"], C["short_name"]
LANGS = list(C["strings"])                 # en, ca, es
PATHS = {"en": "", "ca": "ca/", "es": "es/"}
ME = f"{SITE}/#joan"


def icon(name):
    return (SRC / "icons" / f"{name}.svg").read_text(encoding="utf-8")


def slug(tech):
    return tech.lower().replace("+", "p").replace(".", "").replace(" ", "-")


def text(value):
    return escape(value, quote=False)


def attr(value):
    return value.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def ld(data):
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'


# ---------------------------------------------------------------- shared parts

def head(lang, page, root, *, title, desc, og_type, extra_og, scripts, data):
    url = f"{SITE}/{PATHS[lang]}{page}"
    alternates = "".join(
        f'<link rel="alternate" hreflang="{code}" href="{SITE}/{PATHS[target]}{page}">'
        for code, target in [(l, l) for l in LANGS] + [("x-default", "en")])
    lines = [
        "<!DOCTYPE html>",
        f'<html lang="{lang}">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>{text(title)}</title>",
        f'<meta name="description" content="{attr(desc)}">',
        f'<meta name="author" content="{NAME}">',
        f'<link rel="canonical" href="{url}">',
        alternates,
        f'<meta property="og:type" content="{og_type}">',
        f'<meta property="og:title" content="{attr(title)}">',
        f'<meta property="og:description" content="{attr(desc)}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:site_name" content="{SHORT}">',
        f'<meta property="og:locale" content="{C["strings"][lang]["loc"]}">',
        *extra_og,
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="color-scheme" content="light dark">',
        f'<link rel="icon" href="{root}assets/img/favicon.svg" type="image/svg+xml">',
        f'<link rel="apple-touch-icon" href="{root}assets/img/apple-touch-icon.png">',
        *scripts,
        f'<link rel="stylesheet" href="{root}styles.css">',
        *[ld(d) for d in data],
        "</head>",
    ]
    return "\n".join(lines)


def logo(css, root, alt, width, height):
    return "".join(
        f'<img class="{css} {colour}" src="{root}assets/img/logo-{colour}.svg" alt="{alt}" '
        f'width="{width}" height="{height}">' for colour in ("black", "white"))


def header(lang, root, home, anchors, lang_links, button_data=""):
    t = C["strings"][lang]
    nav = "".join(
        f'<a href="{anchors}#{anchor}" data-i18n="nav{i}">{t[f"nav{i}"]}</a>'
        for i, anchor in enumerate(["projects", "skills", "education", "contact"]))
    langs = "".join(
        f'<a href="{href}" hreflang="{code}" lang="{code}"'
        + (' aria-current="page"' if code == lang else "") + f">{code.upper()}</a>"
        for code, href in lang_links)
    return f'''<body>
<a class="skip" href="#main" data-i18n="skip">{t["skip"]}</a>
<div class="wrap">
<header class="top">
<a class="home" href="{home}">{logo("mini", root, SHORT, 48, 38)}</a>
<nav aria-label="{t["navmain"]}" data-i18n-label="navmain">{nav}</nav>
<div class="tools">
<nav class="langs" aria-label="{t["pick"]}" data-i18n-label="pick">{langs}</nav>
<button type="button" id="theme"{button_data} hidden>{icon("moon")}{icon("sun")}<span class="label">{t["toDark"]}</span></button>
</div>
</header>'''


def t_span(lang, key):
    return f'<span data-i18n="{key}">{text(C["strings"][lang][key])}</span>'


def footer(lang):
    email = C["email"]
    return f'''<footer id="contact"><h2>{icon("contact")}{t_span(lang, "find")}</h2><p class="commission" data-i18n="commission">{text(C["strings"][lang]["commission"])}</p>
<p class="contact"><!--email_off--><a href="mailto:{email}">{icon("mail")}{email}</a><!--/email_off--><a href="{C["linkedin"]}" rel="me">{icon("linkedin")}LinkedIn</a><a href="{C["github"]}" rel="me">{icon("github")}GitHub</a></p></footer>
</div>
</body>
</html>
'''


# ---------------------------------------------------------------- home page

def project(lang, p):
    name, repo = p["name"], p["repo"]
    page = f'{p["id"]}/'
    has_page = p["id"] in C["pages"]
    case = f' data-case="{page}"' if has_page else ""
    main_link = page if has_page else p.get("live", repo)
    stack = "".join(
        f'<li title="{tech}">{icon("tech-" + slug(tech))}<span class="sr">{tech}</span></li>'
        for tech in p["tech"])
    links = ""
    if p.get("live"):
        links += f'<a href="{p["live"]}">{icon("external")}{t_span(lang, "open")}<span class="sr">: {name}</span></a>'
    if has_page:
        links += f'<a href="{page}"{case}>{icon("external")}{t_span(lang, "more")}<span class="sr"> {name}</span></a>'
    links += f'<a href="{repo}">{icon("github")}{t_span(lang, "code")}<span class="sr"> {t_span(lang, "of")} {name}</span></a>'
    return (f'<article class="p" id="{p["id"]}"><h3>{icon("type-" + p["kind"])}<a href="{main_link}"{case}>{name}</a></h3>'
            f'<ul class="stack">{stack}</ul>'
            f'<p class="d" data-i18n="{p["text"]}">{text(C["strings"][lang][p["text"]])}</p>'
            f'<p class="links">{links}</p></article>')


def skill_group(lang, group):
    items = "".join(f'<li>{icon("tech-" + slug(tech))}{tech}</li>' for tech in group["items"])
    return f'<div><dt>{icon(group["icon"])}{t_span(lang, group["key"])}</dt><dd><ul class="ink">{items}</ul></dd></div>'


def degree(lang, d):
    t = C["strings"][lang]
    year = lambda y: f'<time datetime="{y}">{y}</time>'
    end = year(d["end"]) if d["end"] else t_span(lang, "present")
    tag = f' <span class="tag" data-i18n="{d["tag"]}">{text(t[d["tag"]])}</span>' if d["tag"] else ""
    key = d["key"]
    return (f'<li><div><h3 data-i18n="{key}">{text(t[key])}</h3><p class="school">'
            f'<span>{year(d["start"])}–{end} · {d["school"]}</span>{tag}</p></div>'
            f'<p data-i18n="{key}d">{text(t[key + "d"])}</p></li>')


def home_data(lang):
    t = C["strings"][lang]
    current = next(d for d in C["education"] if not d["end"])
    finished = next(d for d in C["education"] if d["end"])
    person = {
        "@type": "Person", "@id": ME, "name": NAME, "alternateName": SHORT, "url": f"{SITE}/",
        "jobTitle": t["job"], "description": t["desc"],
        "address": {"@type": "PostalAddress", "addressLocality": C["city"], "addressCountry": "ES"},
        "affiliation": {"@type": "CollegeOrUniversity", "name": current["school"]},
        "knowsLanguage": [code for code, _ in C["spoken"]], "knowsAbout": C["knows"],
        "email": f'mailto:{C["email"]}', "sameAs": [C["github"], C["linkedin"]],
        "alumniOf": {"@type": "EducationalOrganization", "name": finished["school"]},
    }
    profile = {"@context": "https://schema.org", "@type": "ProfilePage", "url": f"{SITE}/{PATHS[lang]}",
               "inLanguage": lang, "mainEntity": person, "isPartOf": {"@id": f"{SITE}/#website"}}
    graph = [{"@type": "WebSite", "@id": f"{SITE}/#website", "name": SHORT, "url": f"{SITE}/", "inLanguage": LANGS}]
    for p in C["projects"]:
        code = {"@type": "SoftwareSourceCode", "name": p["name"], "codeRepository": p["repo"]}
        if p.get("live"):
            code["url"] = p["live"]
        code["keywords"] = ", ".join(p["tech"])
        code[p["role"]] = {"@id": ME}
        graph.append(code)
    return [profile, {"@context": "https://schema.org", "@graph": graph}]


def home(lang):
    t = C["strings"][lang]
    root = "../" if PATHS[lang] else ""
    lang_links = [(code, f"{root}{PATHS[code]}" or "./") for code in LANGS]
    extra_og = [
        *[f'<meta property="og:locale:alternate" content="{C["strings"][l]["loc"]}">' for l in LANGS if l != lang],
        f'<meta property="og:image" content="{SITE}/assets/img/og.png">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{attr(t["ogalt"])}">',
    ]
    scripts = [
        f'<script src="{root}theme.js"></script>',
        f'<script src="{root}i18n.js" defer></script>',
    ]
    preload = f'<link rel="preload" href="{root}assets/fonts/display.woff2" as="font" type="font/woff2" crossorigin>'
    top = head(lang, "", root, title=t["title"], desc=t["desc"], og_type="profile", extra_og=extra_og,
               scripts=[preload, *scripts], data=home_data(lang))
    projects = "\n".join(project(lang, p) for p in C["projects"])
    skills = "".join(skill_group(lang, g) for g in C["skills"])
    degrees = "\n".join(degree(lang, d) for d in C["education"])
    spoken = "\n".join(
        f'<li><strong data-i18n="{code}">{t[code]}</strong>{t_span(lang, level)}</li>'
        for code, level in C["spoken"])
    return f'''{top}
{header(lang, root, f"{root}{PATHS[lang]}" or "./", "", lang_links)}
<main id="main">
<div class="hero">
<div><h1>{NAME}<span class="vh">, </span><span class="role" data-i18n="role">{text(t["role"])}</span></h1><p class="intro" data-i18n="intro">{text(t["intro"])}</p><p class="tag">{icon("study")}{t_span(lang, "studying")}</p></div>
{logo("big", root, "", 440, 352)}
</div>
<section id="projects"><h2>{icon("projects")}{t_span(lang, "projects")}</h2>
{projects}
</section>
<section id="skills"><h2>{icon("skills")}{t_span(lang, "skills")}</h2><dl>{skills}</dl></section>
<section id="education"><h2>{icon("education")}{t_span(lang, "studies")}</h2>
<ul class="titles">
{degrees}
</ul>
<h3 class="langhead">{icon("languages")}{t_span(lang, "langs_h")}</h3>
<ul class="spoken">
{spoken}
</ul>
</section>
</main>
{footer(lang)}'''


# ---------------------------------------------------------------- project pages

def project_page(lang, project_id):
    t, page = C["strings"][lang], C["pages"][project_id][lang]
    project_ = next(p for p in C["projects"] if p["id"] == project_id)
    path = f"{project_id}/"
    url = f"{SITE}/{PATHS[lang]}{path}"
    root = "../../" if PATHS[lang] else "../"
    lang_links = [(code, "./" if code == lang else f"{root}{PATHS[code]}{path}") for code in LANGS]
    code = {"@context": "https://schema.org", "@type": "SoftwareSourceCode", "name": project_["name"], "url": url,
            "inLanguage": lang, "description": page["desc"], "codeRepository": project_["repo"],
            **project_["code"],
            "contributor": {"@type": "Person", "@id": ME, "name": NAME, "alternateName": SHORT, "url": f"{SITE}/"}}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": t["projects"], "item": f"{SITE}/{PATHS[lang]}"},
        {"@type": "ListItem", "position": 2, "name": project_["name"], "item": url}]}
    top = head(lang, path, root, title=page["title"], desc=page["desc"], og_type="article",
               extra_og=[f'<meta property="og:image" content="{SITE}/assets/img/og.png">'],
               scripts=[f'<script src="{root}theme.js"></script>'], data=[code, crumbs])
    sections = []
    for s in page["sections"]:
        if "list" in s:
            body = "<ul>" + "".join(f"<li>{text(item)}</li>" for item in s["list"]) + "</ul>"
        else:
            body = f'<p>{text(s["text"])}</p>'
        if "link" in s:
            live = (f'<a href="{project_["live"]}">{icon("external")}{text(s["live"])}</a>' if "live" in s else "")
            body += f'<p class="links">{live}<a href="{project_["repo"]}">{icon("github")}{text(s["link"])}</a></p>'
        sections.append(f'<section><h2>{icon(s["icon"])}<span>{text(s["title"])}</span></h2>{body}</section>')
    buttons = f' data-to-dark="{t["toDark"]}" data-to-light="{t["toLight"]}"'
    return f'''{top}
{header(lang, root, "../", "../", lang_links, buttons)}
<main id="main" class="case">
<p class="back"><a href="../#projects">{text(page["back"])}</a></p>
<h1>{project_["name"]}</h1>
<p class="intro">{text(page["intro"])}</p>
<p class="tag">{text(page["tag"])}</p>
{chr(10).join(sections)}
</main>
{footer(lang)}'''


# ---------------------------------------------------------------- other files

def sitemap():
    urls = []
    for page in ["", *[f"{project_id}/" for project_id in C["pages"]]]:
        links = "".join(
            f'    <xhtml:link rel="alternate" hreflang="{code}" href="{SITE}/{PATHS[target]}{page}"/>\n'
            for code, target in [(l, l) for l in LANGS] + [("x-default", "en")])
        urls += [f"  <url>\n    <loc>{SITE}/{PATHS[lang]}{page}</loc>\n{links}  </url>\n" for lang in LANGS]
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + "".join(urls) + "</urlset>\n")


def i18n():
    strings = json.dumps(C["strings"], ensure_ascii=False, indent=2).replace("\n", "\n  ")
    return (SRC / "i18n.js").read_text(encoding="utf-8").replace("__STRINGS__", strings)


def build():
    files = {"i18n.js": i18n(), "sitemap.xml": sitemap()}
    for lang in LANGS:
        files[f"{PATHS[lang]}index.html"] = home(lang)
        for project_id in C["pages"]:
            files[f"{PATHS[lang]}{project_id}/index.html"] = project_page(lang, project_id)
    return files


def main():
    check = "--check" in sys.argv
    stale = []
    for name, content in build().items():
        path = OUT / name
        new = content.encode("utf-8")
        old = path.read_bytes().replace(b"\r\n", b"\n") if path.exists() else None
        if old == new:
            continue
        stale.append(name)
        if not check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(new)
    if check:
        print("Out of date: " + ", ".join(stale) if stale else "OK")
        return 1 if stale else 0
    print("Written: " + ", ".join(stale) if stale else "Nothing changed")
    return 0


def watch():
    print("Watching src/ (Ctrl+C to stop)")
    seen = None
    while True:
        stamp = sorted((str(p), p.stat().st_mtime_ns) for p in SRC.rglob("*") if p.is_file())
        if stamp != seen:
            seen = stamp
            # A new process, so that content.json is read again
            subprocess.run([sys.executable, __file__], check=False)
        time.sleep(1)


if __name__ == "__main__":
    try:
        sys.exit(watch() if "--watch" in sys.argv else main())
    except KeyboardInterrupt:
        pass
