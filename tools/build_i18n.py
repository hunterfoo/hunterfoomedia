#!/usr/bin/env python3
"""Generate EN (/), ZH (/zh/), MS (/ms/) pages from the Chinese source in tools/src_zh/.
Run from repo root: python3 tools/build_i18n.py"""
import re, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from i18n_strings import T
from about_pages import ABOUT
from products_pages import PRODUCTS
from website_page import WD
from services_page import SV, P as SP
from home_v2 import HOME2
import solutions
from demo_page import DM, FOOT_DEMO
from articles_pages import ARTICLES, INDEX as ART_INDEX, index_main, article_main
import datetime
D = "https://www.hunterfoomedia.com"
SRC = "tools/src_zh"
PAGES = []
ART_PATHS = ["/notes/"] + ["/notes/%s/" % a["slug"] for a in ARTICLES]
ALL = ["/", "/services/", "/website-design/", "/about/", "/demo/"] + ART_PATHS + [item["path"] for item in solutions.PAGES.values()]
LANGS = {"en": ("", "en", "en_MY", "EN"), "zh": ("/zh", "zh-Hans", "zh_MY", "中文"), "ms": ("/ms", "ms", "ms_MY", "BM")}
IDX = {"en": 0, "ms": 1}
C = r'[\u3000-\u9fff\uff00-\uffef]'
LEGAL = {"en": "About", "zh": "关于我们", "ms": "Tentang Kami"}
MENU = {"en": ("Menu", "Close"), "zh": ("菜单", "关闭"), "ms": ("Menu", "Tutup")}

# Google Fonts: preconnect + stylesheet in <head> (do not @import from CSS).
FONT_HREF = "https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Noto+Sans+SC:wght@400;500;600;700;800&display=swap"
FONT_LINKS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    '<link rel="stylesheet" href="%s">\n' % FONT_HREF
)

FONT_HREF_LATIN = "https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&display=swap"

def ensure_font_links(s, lang="zh"):
    """Insert font preconnect + stylesheet once, just before /styles.css (or </head>).
    Noto Sans SC is only needed on /zh/ pages; EN and MS pages load DM Sans only."""
    if lang != "zh":
        s = s.replace(FONT_HREF, FONT_HREF_LATIN)
    if "fonts.googleapis.com/css2" in s and "fonts.gstatic.com" in s:
        return s
    needle = '<link rel="stylesheet" href="/styles.css">'
    if needle in s:
        return s.replace(needle, FONT_LINKS + needle, 1)
    return s.replace("</head>", FONT_LINKS + "</head>", 1)

SUF = {"en": " a year", "ms": " setahun"}

ORG = {"@type": ["Organization", "ProfessionalService"], "@id": D + "/#organization", "name": "Hunter Foo Media",
       "legalName": "HF Media Solution", "alternateName": "Hunter Foo Media",
       "identifier": {"@type": "PropertyValue", "propertyID": "Malaysia business registration (SSM)", "value": "IP0633909-U"},
       "url": D + "/", "logo": D + "/assets/hfm-logo.png", "email": "hunter@hunterfoomedia.com", "telephone": "+60 19-627 3143",
       "address": {"@type": "PostalAddress", "streetAddress": "D-1-28, Residensi Bandar Razak, Salak Selatan", "postalCode": "57100",
                   "addressLocality": "Kuala Lumpur", "addressRegion": "Wilayah Persekutuan Kuala Lumpur", "addressCountry": "MY"},
       "areaServed": [{"@type": "Country", "name": "Malaysia"}, {"@type": "Country", "name": "Singapore"}],
       # GBP: cid is int("0x7fc62cbd2152987d", 16) from Maps place id (verified).
       # geo from Hunter's official Maps embed pin (2026-11-16); do not guess coordinates.
       # sameAs: keep the Maps cid and the personal LinkedIn profile; Facebook is the
       # www host (not web.facebook.com). Order follows Hunter's footer order (2026-12-30); company LinkedIn kept in sameAs only.
       "sameAs": ["https://www.linkedin.com/in/hunterfoo3143/",
                  "https://www.facebook.com/hunterfoomedia",
                  "https://www.instagram.com/hunterfoomedia/",
                  "https://www.youtube.com/@hunterfoomedia",
                  "https://x.com/hunterfooai",
                  "https://www.google.com/maps?cid=9207095679025059965",
                  "https://www.linkedin.com/company/hf-media-solution/"],
       "hasMap": "https://www.google.com/maps?cid=9207095679025059965",
       "geo": {"@type": "GeoCoordinates", "latitude": 3.108995, "longitude": 101.702564},
       "knowsAbout": ["AI agency", "AI automation for SMEs", "Forward Deployed Engineer (FDE)", "custom AI development",
                      "WhatsApp AI automation", "Google Business Profile management"],
       "founder": {"@id": D + "/#founder"},
       "contactPoint": [{"@type": "ContactPoint", "telephone": "+60 19-627 3143", "email": "hunter@hunterfoomedia.com",
                         "contactType": "customer service", "url": "https://wa.me/60196273143",
                         "availableLanguage": ["en", "zh-Hans", "ms"], "areaServed": ["MY", "SG"]}]}

def tr(s, lang):
    if lang == "zh": return s
    i = IDX[lang]
    def sub_text(m):
        raw = m.group(1); core = raw.strip()
        if core in T:
            lead = raw[:len(raw) - len(raw.lstrip())]; trail = raw[len(raw.rstrip()):]
            return ">" + lead + T[core][i] + trail + "<"
        return m.group(0)
    def sub_q(m):
        core = m.group(1)
        return '"' + T[core][i].replace('"', '&quot;' if m.group(0) else '"') + '"' if core in T else m.group(0)
    s = re.sub(r'>([^<>]*' + C + r'[^<>]*)<', sub_text, s)
    s = re.sub(r'"([^"<>]*' + C + r'[^"<>]*)"', lambda m: '"' + T[m.group(1)][i].replace('"', '\u201d') + '"' if m.group(1) in T else m.group(0), s)
    return s

def L(p, path):  # localized absolute path
    return p + path

def rewrite_urls(s, p):
    if not p: return s
    s = re.sub(r'href="/(?!/|assets/|zh/|ms/|[^"]*\.(?:css|js|png|jpg|webp|svg|ico|xml|txt|pdf)")([^"]*)"', lambda m: 'href="%s/%s"' % (p, m.group(1)), s)
    s = re.sub(re.escape(D) + r'/(?!assets/|#organization|#founder|#website|zh/|ms/)([^"\s?]*)', lambda m: "%s%s/%s" % (D, p, m.group(1)), s)
    return s

def alternates(path):
    out = ['<link rel="alternate" hreflang="%s" href="%s%s%s">' % (LANGS[k][1], D, LANGS[k][0], path) for k in LANGS]
    out.append('<link rel="alternate" hreflang="x-default" href="%s%s">' % (D, path))
    return "\n".join(out)

def switcher(path, lang):
    a = []
    for k, (p, hl, _, label) in LANGS.items():
        cur = ' aria-current="true"' if k == lang else ''
        a.append('<a href="%s%s" hreflang="%s" lang="%s"%s>%s</a>' % (p, path, hl, hl, cur, label))
    return '<div class="lang-switch" role="navigation" aria-label="Language">' + ' <span aria-hidden="true">|</span> '.join(a) + '</div>'

ADDR_FOOT = "D-1-28, Residensi Bandar Razak, Salak Selatan, 57100 Kuala Lumpur, Wilayah Persekutuan Kuala Lumpur, Malaysia"

def legal(lang, p):
    return ('<p class="legal">© <span id="year">2026</span> HF Media Solution (IP0633909-U) · Hunter Foo Media · '
            'WhatsApp <a href="https://wa.me/60196273143">+60 19-627 3143</a> · <!--email_off--><a href="mailto:hunter@hunterfoomedia.com">hunter@hunterfoomedia.com</a><!--/email_off--> · '
            '%s · '
            '<a href="%s/about/">%s</a></p>' % (ADDR_FOOT, p, LEGAL[lang]))

def fix_jsonld(s, lang, path):
    p, hl = LANGS[lang][0], LANGS[lang][1]
    def fix(m):
        data = json.loads(m.group(1))
        g = data.get("@graph", [data])
        g = [n for n in g if n.get("@id") != ORG["@id"] and n.get("@type") not in ("Organization", ORG["@type"])]
        for n in g:
            # VideoObject.inLanguage is the soundtrack (BM uses the English cut), not the page language.
            if "inLanguage" in n and n.get("@type") != "VideoObject": n["inLanguage"] = hl
            if n.get("@type") in ("WebPage", "FAQPage", "AboutPage"): n["inLanguage"] = hl
            if n.get("@type") == "WebSite": n["url"] = D + "/"; n["inLanguage"] = ["en", "zh-Hans", "ms"]
            if n.get("@type") == "Person": n["url"] = D + p + "/about/"
        g.insert(0, ORG)
        return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False, separators=(",", ":")) + '</script>'
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix, s, flags=re.S)

# Simplified navigation (2026-11-13): header = Services / Website / Notes / About; footer = grouped, not repeating the header.
NAV = {"en": [("services", "/services/", "Services"), ("website", "/website-design/", "Website"), ("notes", "/notes/", "Notes"), ("about", "/about/", "About")],
       "zh": [("services", "/services/", "服务"), ("website", "/website-design/", "网站"), ("notes", "/notes/", "笔记"), ("about", "/about/", "关于我们")],
       "ms": [("services", "/services/", "Perkhidmatan"), ("website", "/website-design/", "Laman Web"), ("notes", "/notes/", "Catatan"), ("about", "/about/", "Tentang Kami")]}
FOOT_G = {"en": ("Services", "Contact"), "zh": ("服务", "联系"), "ms": ("Perkhidmatan", "Hubungi")}
FOOT_SOCIAL_LABEL = {"en": "Social", "zh": "社交", "ms": "Sosial"}
# Visible names stay in the brand's own spelling. aria-label says which profile it is.
_SOC = {
    "facebook": '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><path fill="currentColor" d="M14.2 8.5V6.9c0-.7.4-1 .9-1H17V3.5h-2.1C12.2 3.5 11 4.9 11 7.1V8.5H9v2.7h2V20.5h3.1v-9.3h2.2l.3-2.7h-2.4z"/></svg>',
    "linkedin": '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><path fill="currentColor" d="M5.7 9H3.2v11.3h2.5V9zM4.45 3.6a1.5 1.5 0 1 0 0 3 1.5 1.5 0 0 0 0-3zM20.8 13.7c0-3.2-1.7-4.7-4-4.7-1.8 0-2.6 1-3.1 1.7V9H11v11.3h2.5v-6.3c0-.3 0-.7.1-1 .3-.7.9-1.5 2-1.5 1.4 0 2 1.1 2 2.7v6.1h2.5v-6.6z"/></svg>',
    "x": '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><path fill="currentColor" d="M16.7 4h2.5l-5.5 6.3L20.4 20h-4.8l-3.7-4.9L8 20H5.5l5.9-6.8L4 4h4.9l3.3 4.4L16.7 4zm-.9 14.4h1.4L8.3 5.5H6.8l9 12.9z"/></svg>',
    "instagram": '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><path fill="currentColor" d="M12 7.3a4.7 4.7 0 1 0 0 9.4 4.7 4.7 0 0 0 0-9.4zm0 7.7a3 3 0 1 1 0-6 3 3 0 0 1 0 6zm6-7.9a1.1 1.1 0 1 1-2.2 0 1.1 1.1 0 0 1 2.2 0zM12 4.6c2.4 0 2.7 0 3.6.1 2.4.1 3.6 1.3 3.7 3.7.1.9.1 1.2.1 3.6s0 2.7-.1 3.6c-.1 2.4-1.3 3.6-3.7 3.7-.9.1-1.2.1-3.6.1s-2.7 0-3.6-.1c-2.4-.1-3.6-1.3-3.7-3.7-.1-.9-.1-1.2-.1-3.6s0-2.7.1-3.6C4.8 6 6 4.8 8.4 4.7c.9-.1 1.2-.1 3.6-.1zM12 3c-2.4 0-2.8 0-3.7.1C5.1 3.2 3.2 5.1 3.1 8.3 3 9.2 3 9.6 3 12s0 2.8.1 3.7c.1 3.2 2 5.1 5.2 5.2.9.1 1.3.1 3.7.1s2.8 0 3.7-.1c3.2-.1 5.1-2 5.2-5.2.1-.9.1-1.3.1-3.7s0-2.8-.1-3.7c-.1-3.2-2-5.1-5.2-5.2C14.8 3 14.4 3 12 3z"/></svg>',
    "youtube": '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><path fill="currentColor" d="M21.6 7.2a2.5 2.5 0 0 0-1.8-1.8C18.2 5 12 5 12 5s-6.2 0-7.8.4A2.5 2.5 0 0 0 2.4 7.2C2 8.8 2 12 2 12s0 3.2.4 4.8a2.5 2.5 0 0 0 1.8 1.8C5.8 19 12 19 12 19s6.2 0 7.8-.4a2.5 2.5 0 0 0 1.8-1.8c.4-1.6.4-4.8.4-4.8s0-3.2-.4-4.8zM10 15V9l5.2 3-5.2 3z"/></svg>',
}
# hrefs are the canonical profiles. rel is noopener only (no nofollow): these are entity signals.
# Order per Hunter (2026-12-30): LinkedIn (personal), Facebook, Instagram, YouTube, X.
SOCIAL_LINKS = [
    ("linkedin", "https://www.linkedin.com/in/hunterfoo3143/",
     {"en": "LinkedIn", "zh": "LinkedIn", "ms": "LinkedIn"},
     {"en": "Hunter Foo on LinkedIn", "zh": "Hunter Foo 的 LinkedIn", "ms": "Hunter Foo di LinkedIn"}),
    ("facebook", "https://www.facebook.com/hunterfoomedia",
     {"en": "Facebook", "zh": "Facebook", "ms": "Facebook"},
     {"en": "Hunter Foo Media on Facebook", "zh": "Hunter Foo Media 的 Facebook", "ms": "Hunter Foo Media di Facebook"}),
    ("instagram", "https://www.instagram.com/hunterfoomedia/",
     {"en": "Instagram", "zh": "Instagram", "ms": "Instagram"},
     {"en": "Hunter Foo Media on Instagram", "zh": "Hunter Foo Media 的 Instagram", "ms": "Hunter Foo Media di Instagram"}),
    ("youtube", "https://www.youtube.com/@hunterfoomedia",
     {"en": "YouTube", "zh": "YouTube", "ms": "YouTube"},
     {"en": "Hunter Foo Media on YouTube", "zh": "Hunter Foo Media 的 YouTube", "ms": "Hunter Foo Media di YouTube"}),
    ("x", "https://x.com/hunterfooai",
     {"en": "X", "zh": "X", "ms": "X"},
     {"en": "Hunter Foo Media on X", "zh": "Hunter Foo Media 的 X", "ms": "Hunter Foo Media di X"}),
]
def social_html(lang):
    links = "".join(
        '<a href="%s" target="_blank" rel="noopener" aria-label="%s">%s<span>%s</span></a>'
        % (href, aria[lang], _SOC[icon], label[lang])
        for icon, href, label, aria in SOCIAL_LINKS)
    return '<nav class="footer-social" aria-label="%s"><strong>%s</strong>%s</nav>' % (
        FOOT_SOCIAL_LABEL[lang], FOOT_SOCIAL_LABEL[lang], links)
def _cur(path):
    if path == "/services/": return "services"
    if path == "/website-design/": return "website"
    if path.startswith("/notes/"): return "notes"
    if path == "/about/": return "about"
    return None
def nav_html(lang, path):
    p = LANGS[lang][0]; c = _cur(path)
    return "".join('<a href="%s%s"%s>%s</a>' % (p, h, ' aria-current="page"' if k == c else "", t) for k, h, t in NAV[lang])
def foot_html(lang):
    p = LANGS[lang][0]
    short = lambda n: re.split(r"\s*[｜|]\s*", re.sub(r"（.*?）", "", n), maxsplit=1)[0]
    svc = "".join('<a href="%s%s">%s</a>' % (p, "/website-design/" if sid == "website-building" else "/services/#" + sid, short(name))
                  for sid, name, d_, pr, l_ in SP[lang]["services"])
    ct = ('<a href="https://wa.me/60196273143" target="_blank" rel="noopener noreferrer">WhatsApp +60 19-627 3143</a>'
          '<!--email_off--><a href="mailto:hunter@hunterfoomedia.com">hunter@hunterfoomedia.com</a><!--/email_off-->')
    svc += '<a href="%s/demo/">%s</a>' % (p, FOOT_DEMO[lang])
    return ('<div class="fn-g"><strong>%s</strong>%s</div><div class="fn-g"><strong>%s</strong>%s</div>' % (FOOT_G[lang][0], svc, FOOT_G[lang][1], ct))

def build(src, path, lang):
    p, hl, loc, _ = LANGS[lang]
    s = src
    s = ensure_font_links(s, lang)
    s = re.sub(r'(<nav class="compact" aria-label="[^"]*">).*?</nav>', r'\1@@NAV@@</nav>', s, count=1, flags=re.S)
    s = re.sub(r'(<nav class="footer-nav" aria-label="[^"]*">).*?</nav>', r'\1@@FNAV@@</nav>', s, count=1, flags=re.S)
    if lang != "zh":
        s = s.replace('"一年 "+f(one*12)', 'f(one*12)+"%s"' % SUF[lang]).replace('"一年 "+f(one)', 'f(one)+"%s"' % SUF[lang])
        s = s.replace('(i==="y1"||i==="y12"?"一年 ":"")+"RM ____"', '"RM ____"+(i==="y1"||i==="y12"?"%s":"")' % SUF[lang])
    s = tr(s, lang)
    s = s.replace('href="/#about"', 'href="/about/"')
    s = rewrite_urls(s, p)
    s = s.replace('@@NAV@@', nav_html(lang, path)).replace('@@FNAV@@', foot_html(lang))
    s = s.replace('<div class="footer-bottom">', social_html(lang) + '\n<div class="footer-bottom">', 1)
    s = re.sub(r'<html lang="[^"]*">', '<html lang="%s">' % hl, s, 1)
    s = s.replace('content="zh_MY"', 'content="%s"' % loc)
    s = re.sub(r'(<link rel="canonical" href="[^"]*">)', lambda m: m.group(1) + "\n" + alternates(path), s, 1)
    s = fix_jsonld(s, lang, path)
    sw = switcher(path, lang)
    if '<a class="btn sm wa"' in s:
        s = s.replace('<a class="btn sm wa"', sw + '\n    <a class="btn sm wa"', 1)
    else:
        s = s.replace('<div class="header-actions">', '<div class="header-actions">' + sw, 1)
    # mobile hamburger menu
    ml = MENU[lang]
    btn = ('<button type="button" class="menu-toggle" aria-expanded="false" aria-controls="site-menu" data-open="%s" data-close="%s">'
           '<span class="bars" aria-hidden="true"></span><span class="lbl">%s</span></button>\n') % (ml[0], ml[1], ml[0])
    s = re.sub(r'<nav( class="compact")? aria-label="([^"]*)">', lambda m: btn + '<nav id="site-menu"%s aria-label="%s">' % (m.group(1) or '', m.group(2)), s, 1)
    hn = re.search(r'<nav id="site-menu".*?</nav>', s, re.S)
    if hn and ('href="%s/about/"' % p) not in hn.group(0):
        s = s[:hn.end() - 6] + '<a class="m-only" href="%s/about/">%s</a>' % (p, LEGAL[lang]) + s[hn.end() - 6:]
    s = s.replace('</head>', '<link rel="stylesheet" href="/assets/mobile-nav.css">\n<link rel="stylesheet" href="/assets/polish.css">\n</head>', 1)
    s = s.replace('</body>', '<script src="/assets/mobile-nav.js" defer></script>\n</body>', 1)
    s = re.sub(r'<p style="margin-top:10px;font-size:12.5px">© <span id="year">2026</span> Hunter Foo Media</p>', '', s)
    s = s.replace('<span>© <span id="year">2026</span> Hunter Foo Media</span>', '<span>Hunter Foo Media</span>')
    s = s.replace('</footer>', legal(lang, p) + '\n</footer>', 1)
    if lang == "en": s = re.sub(r'\s*<p class="en">.*?</p>', '', s)
    if lang != "zh":
        left = sorted(set(re.findall(r'[^<>"]*' + C + r'[^<>"]*', re.sub(r'<script.*?</script>|lang="zh-Hans"[^>]*>[^<]*', '', s, flags=re.S))))
        left = [x for x in left if x.strip() not in ("中文",)]
        if left: print("UNTRANSLATED", lang, path, left)
    return s

import hashlib
def _v(m):
    fp = m.group(2).lstrip("/")
    if not os.path.isfile(fp): return m.group(0)
    return '%s%s?v=%s"' % (m.group(1), m.group(2), hashlib.md5(open(fp, "rb").read()).hexdigest()[:8])

def bust(html):
    # cache-busting: version every local css/js reference by content hash
    return re.sub(r'((?:href|src)=")(/(?:assets/)?[A-Za-z0-9._-]+\.(?:css|js))"', _v, html)

def write(lang, path, html):
    html = bust(html)
    out = (LANGS[lang][0].lstrip("/") + path).lstrip("/")
    os.makedirs(out or ".", exist_ok=True) if out else None
    with open(os.path.join(out, "index.html"), "w") as f: f.write(html)

for lang in LANGS:
    for path in PAGES:
        src = open(os.path.join(SRC, path.lstrip("/"), "index.html")).read()
        write(lang, path, build(src, path, lang))
    # Homepage: built from the AI automation page shell (same template as Products / About / Notes)
    shell = open(os.path.join(SRC, "services/ai-automation/index.html")).read()
    a = HOME2[lang]
    shell = re.sub(r'<title>.*?</title>', lambda m: '<title>%s</title>' % a["title"], shell)
    shell = re.sub(r'<meta name="description" content="[^"]*">', lambda m: '<meta name="description" content="%s">' % a["desc"], shell)
    shell = re.sub(r'<meta (property|name)="(og|twitter):title" content="[^"]*">', lambda m: '<meta %s="%s:title" content="%s">' % (m.group(1), m.group(2), a["title"]), shell)
    shell = re.sub(r'<meta (property|name)="(og|twitter):description" content="[^"]*">', lambda m: '<meta %s="%s:description" content="%s">' % (m.group(1), m.group(2), a["desc"]), shell)
    shell = shell.replace(D + "/services/ai-automation/", D + "/").replace(' aria-current="page"', '')
    shell = shell.replace('<meta name="robots" content="index,follow">', '<meta name="robots" content="index,follow">\n<meta name="msvalidate.01" content="BFCF075D4216FA548FE3B322C5FD77B6" />')
    shell = shell.replace('<link rel="stylesheet" href="/styles.css">', '<link rel="stylesheet" href="/styles.css">\n<link rel="stylesheet" href="/assets/products.css">\n<link rel="stylesheet" href="/assets/home.css">')
    shell = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(a["ld"], ensure_ascii=False) + '</script>', shell, flags=re.S)
    shell = re.sub(r'<main id="main">.*</main>', lambda m: '<main id="main">' + a["main"] + '</main>', shell, flags=re.S)
    write(lang, "/", build(shell, "/", lang).replace("__EN__", "/").replace("__ZH__", "/zh/").replace("__MS__", "/ms/"))

    # About page: built from the AI automation page shell
    shell = open(os.path.join(SRC, "services/ai-automation/index.html")).read()
    a = ABOUT[lang]
    shell = re.sub(r'<title>.*?</title>', '<title>%s</title>' % a["title"], shell)
    shell = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % a["desc"], shell)
    shell = re.sub(r'<meta (property|name)="(og|twitter):title" content="[^"]*">', lambda m: '<meta %s="%s:title" content="%s">' % (m.group(1), m.group(2), a["title"]), shell)
    shell = re.sub(r'<meta (property|name)="(og|twitter):description" content="[^"]*">', lambda m: '<meta %s="%s:description" content="%s">' % (m.group(1), m.group(2), a["desc"]), shell)
    shell = shell.replace(D + "/services/ai-automation/", D + "/about/").replace(' aria-current="page"', '')
    shell = shell.replace('<a href="/about/">', '<a href="/about/" aria-current="page">')
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "AboutPage", "@id": D + "/about/#webpage", "url": D + "/about/", "name": a["title"], "description": a["desc"], "about": {"@id": D + "/#organization"}, "isPartOf": {"@id": D + "/#website"}},
        {"@type": "Person", "@id": D + "/#founder", "name": "Hunter Foo", "jobTitle": "Founder", "image": D + "/assets/hunter-foo-portrait.jpeg", "sameAs": ["https://www.linkedin.com/in/hunterfoo3143/"], "worksFor": {"@id": D + "/#organization"}}]}
    shell = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', shell, flags=re.S)
    shell = re.sub(r'<main id="main">.*</main>', lambda m: '<main id="main">' + a["main"] + '</main>', shell, flags=re.S)
    write(lang, "/about/", build(shell, "/about/", lang))

    # Website design page (/website-design/): same shell pattern as Products
    shell = open(os.path.join(SRC, "services/ai-automation/index.html")).read()
    a = WD[lang]
    shell = re.sub(r'<title>.*?</title>', lambda m: '<title>%s</title>' % a["title"], shell)
    shell = re.sub(r'<meta name="description" content="[^"]*">', lambda m: '<meta name="description" content="%s">' % a["desc"], shell)
    shell = re.sub(r'<meta (property|name)="(og|twitter):title" content="[^"]*">', lambda m: '<meta %s="%s:title" content="%s">' % (m.group(1), m.group(2), a["title"]), shell)
    shell = re.sub(r'<meta (property|name)="(og|twitter):description" content="[^"]*">', lambda m: '<meta %s="%s:description" content="%s">' % (m.group(1), m.group(2), a["desc"]), shell)
    shell = shell.replace(D + "/services/ai-automation/", D + "/website-design/").replace(' aria-current="page"', '')
    shell = shell.replace('<a href="/website-design/">', '<a href="/website-design/" aria-current="page">', 1)
    shell = shell.replace('<link rel="stylesheet" href="/styles.css">', '<link rel="stylesheet" href="/styles.css">\n<link rel="stylesheet" href="/assets/products.css">\n<link rel="stylesheet" href="/assets/home.css">')
    shell = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(a["ld"], ensure_ascii=False) + '</script>', shell, flags=re.S)
    shell = re.sub(r'<main id="main">.*</main>', lambda m: '<main id="main">' + a["main"] + '</main>', shell, flags=re.S)
    write(lang, "/website-design/", build(shell, "/website-design/", lang))

    # Services page (/services/): the five services + "what our AI can do" (same shell pattern as Website design)
    shell = open(os.path.join(SRC, "services/ai-automation/index.html")).read()
    a = SV[lang]
    shell = re.sub(r'<title>.*?</title>', lambda m: '<title>%s</title>' % a["title"], shell)
    shell = re.sub(r'<meta name="description" content="[^"]*">', lambda m: '<meta name="description" content="%s">' % a["desc"], shell)
    shell = re.sub(r'<meta (property|name)="(og|twitter):title" content="[^"]*">', lambda m: '<meta %s="%s:title" content="%s">' % (m.group(1), m.group(2), a["title"]), shell)
    shell = re.sub(r'<meta (property|name)="(og|twitter):description" content="[^"]*">', lambda m: '<meta %s="%s:description" content="%s">' % (m.group(1), m.group(2), a["desc"]), shell)
    shell = shell.replace(D + "/services/ai-automation/", D + "/services/").replace(' aria-current="page"', '')
    shell = shell.replace('<link rel="stylesheet" href="/styles.css">', '<link rel="stylesheet" href="/styles.css">\n<link rel="stylesheet" href="/assets/products.css">\n<link rel="stylesheet" href="/assets/home.css">')
    shell = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(a["ld"], ensure_ascii=False) + '</script>', shell, flags=re.S)
    shell = re.sub(r'<main id="main">.*</main>', lambda m: '<main id="main">' + a["main"] + '</main>', shell, flags=re.S)
    write(lang, "/services/", build(shell, "/services/", lang))

    # AI demo page (/demo/): click-to-try simulation of the six digital employees (static, client-side)
    shell = open(os.path.join(SRC, "services/ai-automation/index.html")).read()
    a = DM[lang]
    shell = re.sub(r'<title>.*?</title>', lambda m: '<title>%s</title>' % a["title"], shell)
    shell = re.sub(r'<meta name="description" content="[^"]*">', lambda m: '<meta name="description" content="%s">' % a["desc"], shell)
    shell = re.sub(r'<meta (property|name)="(og|twitter):title" content="[^"]*">', lambda m: '<meta %s="%s:title" content="%s">' % (m.group(1), m.group(2), a["title"]), shell)
    shell = re.sub(r'<meta (property|name)="(og|twitter):description" content="[^"]*">', lambda m: '<meta %s="%s:description" content="%s">' % (m.group(1), m.group(2), a["desc"]), shell)
    shell = shell.replace(D + "/services/ai-automation/", D + "/demo/").replace(' aria-current="page"', '')
    shell = shell.replace('<link rel="stylesheet" href="/styles.css">', '<link rel="stylesheet" href="/styles.css">\n<link rel="stylesheet" href="/assets/products.css">\n<link rel="stylesheet" href="/assets/home.css">\n<link rel="stylesheet" href="/assets/demo.css">')
    shell = shell.replace('</body>', '<script src="/assets/demo.js" defer></script>\n</body>', 1)
    shell = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(a["ld"], ensure_ascii=False) + '</script>', shell, flags=re.S)
    shell = re.sub(r'<main id="main">.*</main>', lambda m: '<main id="main">' + a["main"] + '</main>', shell, flags=re.S)
    write(lang, "/demo/", build(shell, "/demo/", lang))

    # Notes (formerly Articles): index + each article, same shell pattern as About
    def art_shell(title, desc, path, ogtype="website", og_image=None, og_alt=None):
        sh = open(os.path.join(SRC, "services/ai-automation/index.html")).read()
        sh = re.sub(r'<title>.*?</title>', lambda m: '<title>%s</title>' % title, sh)
        sh = re.sub(r'<meta name="description" content="[^"]*">', lambda m: '<meta name="description" content="%s">' % desc, sh)
        sh = re.sub(r'<meta (property|name)="(og|twitter):title" content="[^"]*">', lambda m: '<meta %s="%s:title" content="%s">' % (m.group(1), m.group(2), title), sh)
        sh = re.sub(r'<meta (property|name)="(og|twitter):description" content="[^"]*">', lambda m: '<meta %s="%s:description" content="%s">' % (m.group(1), m.group(2), desc), sh)
        sh = sh.replace('<meta property="og:type" content="website">', '<meta property="og:type" content="%s">' % ogtype)
        if og_image:
            sh = re.sub(r'(<meta property="og:image" content=")[^"]*(">)', lambda m: m.group(1) + og_image + m.group(2), sh)
            sh = re.sub(r'(<meta name="twitter:image" content=")[^"]*(">)', lambda m: m.group(1) + og_image + m.group(2), sh)
            if og_alt:
                sh = re.sub(r'(<meta property="og:image:alt" content=")[^"]*(">)', lambda m: m.group(1) + og_alt.replace("&", "&amp;").replace('"', "&quot;") + m.group(2), sh)
        sh = sh.replace(D + "/services/ai-automation/", D + path).replace(' aria-current="page"', '')
        sh = sh.replace('<a href="/notes/">', '<a href="/notes/" aria-current="page">')
        return sh
    def put(sh, ld, main):
        sh = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', sh, flags=re.S)
        return re.sub(r'<main id="main">.*</main>', lambda m: '<main id="main">' + main + '</main>', sh, flags=re.S)
    hl = LANGS[lang][1]; p = LANGS[lang][0]
    ai = ART_INDEX[lang]; iu = D + "/notes/"
    crumbs = lambda items: {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}
    # Reuse the existing shell, site styles and language routing for service guides.
    for key, guide in solutions.PAGES.items():
        path = guide["path"]
        title, desc, main, ld = solutions.render(key, lang, D, crumbs)
        shell = art_shell(title, desc, path).replace(' aria-current="page"', '')
        shell = shell.replace('</head>', '<link rel="stylesheet" href="/assets/products.css">\n<link rel="stylesheet" href="/assets/home.css">\n</head>')
        write(lang, path, build(put(shell, ld, main), path, lang))
    PUB = {"@type": "Organization", "name": "HF Media Solution", "legalName": "HF Media Solution", "alternateName": "Hunter Foo Media",
           "identifier": {"@type": "PropertyValue", "propertyID": "Malaysia business registration (SSM)", "value": "IP0633909-U"},
           "url": D + "/", "logo": {"@type": "ImageObject", "url": D + "/assets/hfm-logo-512.png"}}
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": iu + "#webpage", "url": iu, "name": ai["title"], "description": ai["desc"], "inLanguage": hl, "isPartOf": {"@id": D + "/#website"},
         "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": iu + a["slug"] + "/", "name": a[lang]["h1"]} for i, a in enumerate(ARTICLES)]}},
        crumbs([(ai["crumb"], D + "/"), (ai["h1"].rstrip(".。"), iu)])]}
    write(lang, "/notes/", build(put(art_shell(ai["title"], ai["desc"], "/notes/"), ld, index_main(lang, p)), "/notes/", lang))
    for a in ARTICLES:
        t = a[lang]; path = "/notes/%s/" % a["slug"]; au = D + path
        cover = a.get("cover") or {}
        img_url = D + cover["src"] if cover.get("src") else D + "/assets/og-image.jpg"
        og_alt = (cover.get(lang) or {}).get("alt")
        graph = [
            {"@type": "Article", "@id": au + "#article", "headline": t["h1"], "description": t["desc"], "inLanguage": hl, "url": au,
             "mainEntityOfPage": {"@type": "WebPage", "@id": au}, "datePublished": a["date"], "dateModified": a.get("modified", a["date"]),
             "image": img_url, "author": {"@type": "Person", "@id": D + "/#founder", "name": "Hunter Foo", "url": D + "/about/"},
             "publisher": PUB, "isPartOf": {"@id": D + "/#website"}},
            crumbs([(ai["crumb"], D + "/"), (ai["h1"].rstrip(".。"), iu), (t["h1"], au)])]
        faqs = (a.get("faq") or {}).get(lang) or []
        if faqs:
            graph.append({"@type": "FAQPage", "@id": au + "#faq", "url": au + "#faq", "inLanguage": hl, "isPartOf": {"@id": au},
                          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in faqs]})
        ld = {"@context": "https://schema.org", "@graph": graph}
        write(lang, path, build(put(art_shell(t["title"], t["desc"], path, "article", og_image=img_url if cover else None, og_alt=og_alt), ld, article_main(lang, a, p)), path, lang))

# sitemap
# <lastmod> = date (Asia/Kuala_Lumpur) the page's content last changed, not the build date:
#  - generated HTML differs from the committed version -> today (MYT)
#  - otherwise -> committer date of the newest commit that changed this file's normalized content
#    (cache-busting ?v=hash values are ignored, so a CSS/JS-only change doesn't bump every page)
#  - git unavailable -> keep the lastmod already in sitemap.xml (else today)
# Deterministic: rebuilding with no source changes yields an identical sitemap.xml.
import subprocess
MYT = datetime.timezone(datetime.timedelta(hours=8))
TODAY = datetime.datetime.now(MYT).date().isoformat()
def _norm(b):
    return re.sub(rb'\?v=[0-9a-f]{8}"', b'"', b or b"").strip() if b is not None else None
def _git(*a):
    r = subprocess.run(("git",) + a, capture_output=True)
    return r.stdout if r.returncode == 0 else None
def _blob(rev, fp):
    return _git("show", "%s:%s" % (rev, fp))
_prev = {}
if os.path.isfile("sitemap.xml"):
    _prev = dict(re.findall(r"<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>", open("sitemap.xml").read()))
def lastmod(loc, fp):
    if _git("rev-parse", "--git-dir") is None:
        return _prev.get(loc, TODAY)
    cur = _norm(open(fp, "rb").read())
    if _norm(_blob("HEAD", fp)) != cur:
        return TODAY
    for line in (_git("log", "--format=%H %ct", "HEAD", "--", fp) or b"").decode().split("\n"):
        if not line: continue
        h, ts = line.split()
        if _norm(_blob(h, fp)) != _norm(_blob(h + "^", fp)):
            return datetime.datetime.fromtimestamp(int(ts), MYT).date().isoformat()
    return _prev.get(loc, TODAY)
urls = []
for path in ALL:
    for k in LANGS:
        alt = "".join('\n    <xhtml:link rel="alternate" hreflang="%s" href="%s%s%s"/>' % (LANGS[j][1], D, LANGS[j][0], path) for j in LANGS)
        alt += '\n    <xhtml:link rel="alternate" hreflang="x-default" href="%s%s"/>' % (D, path)
        loc = D + LANGS[k][0] + path
        fp = (LANGS[k][0].lstrip("/") + path).lstrip("/") + "index.html"
        urls.append('  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>%s\n  </url>' % (loc, lastmod(loc, fp), alt))
open("sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")
print("done")
