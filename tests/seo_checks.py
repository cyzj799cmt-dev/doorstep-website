"""B5 checks: every page against tests/page_sheet.json (the approved page sheet), metadata, JSON-LD, claims, demo state."""
import html
import json
import re
from pathlib import Path

import build

TESTS = Path(__file__).resolve().parent
ROOT_URL = "https://cyzj799cmt-dev.github.io/doorstep-website/"
NOTICE = {"en": "Fictional university project. No bookings or enquiries are accepted. Please do not enter personal data.",
          "pl": "Fikcyjny projekt studencki. Nie przyjmujemy rezerwacji ani zapytań. Prosimy nie wpisywać danych osobowych."}
SUPPORT = {
    "en": "If a serious problem arises within 14 days of move-in, the payer can choose a full refund of the service fee or a new "
          "search at no charge. Rent and deposits are excluded. We cannot guarantee a replacement home or date.",
    "pl": "Jeśli w ciągu 14 dni od wprowadzenia się wystąpi poważny problem, osoba płacąca może wybrać zwrot całej opłaty za usługę "
          "albo ponowne poszukiwanie bez opłat. Gwarancja nie obejmuje czynszu ani kaucji. Nie gwarantujemy innego mieszkania ani terminu."}
# Claims and channels that must not come back
REMOVED = [r"(?<![\d,.])(?<!1[ \u00a0])290[ \u00a0](PLN|zł)", r"50\s?%", r"referral fee", r"reduced fee", r"obniżon", r"23\s?%", r"\bNIP\b", r"\bREGON\b", r"\bKRS\b",
           r"one of us has been inside", r"ktoś z nas był w", r"opłatę roczną", r"wa\.me", r"mailto:", r"tel:", r"FILL IN", r"UZUPEŁNIJ",
           r"8 weeks", r"8 tygodni", r"takes days", r"kilka dni", r"visited in person or checked", r"Google Analytics is anonymous"]


def text_of(fragment):
    fragment = re.sub(r"<(script|style|svg).*?</\1>|<!--.*?-->", " ", fragment, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", fragment))).strip()


def tags(source, name):
    return [text_of(m) for m in re.findall(rf"<{name}\b[^>]*>(.*?)</{name}>", source, flags=re.S)]


def target(base, page_path, href):
    if href.startswith("#"):
        return href
    return base + href


def static(record, site_dir, base):
    sheet = json.loads((TESTS / "page_sheet.json").read_text(encoding="utf-8"))
    site = build.Site(True, base, site_dir)
    by_path = {site.path(pid, lang): (pid, lang) for pid in build.PAGE for lang in build.LANGS}
    rows, bad, titles, descs = [], [], [], []
    for want in sheet:
        path = want["path"]
        pid, lang = by_path[path]
        src = (site_dir / path / "index.html").read_text(encoding="utf-8")
        body = text_of(src[src.index("<body"):])
        got = {
            "title": tags(src, "title") == [want["title"]],
            "description": [html.unescape(x) for x in re.findall(r'<meta name="description" content="([^"]*)"', src)] == [want["description"]],
            "sharing tags": html.unescape(re.search(r'og:title" content="([^"]*)"', src)[1]) == want["title"]
                            and html.unescape(re.search(r'og:description" content="([^"]*)"', src)[1]) == want["description"]
                            and re.search(r'og:url" content="([^"]*)"', src)[1] == ROOT_URL + path,
            "h1": tags(src, "h1") == [want["h1"]],
            "h2": tags(src, "h2").count(want["h2"]) == 1,
            "h3": tags(src, "h3").count(want["h3"]) == 1,
            "h3 under h2": bool(re.search(rf"<h2[^>]*>{re.escape(html.escape(want['h2'], quote=False))}</h2>(?:(?!<h2).)*?<h3[^>]*>"
                                          rf"{re.escape(html.escape(want['h3'], quote=False))}</h3>", src.replace("&#39;", "'"), re.S)),
            "answer": want["answer"] in body,
            "canonical": re.findall(r'<link rel="canonical" href="([^"]*)"', src) == [ROOT_URL + path],
            "alternates": dict(re.findall(r'<link rel="alternate" hreflang="([^"]*)" href="([^"]*)"', src)) == {
                "en": ROOT_URL + site.path(pid, "en"), "pl": ROOT_URL + site.path(pid, "pl"), "x-default": ROOT_URL + site.path(pid, "en")},
            "lang": f'<html lang="{lang}"' in src,
            "noindex": src.count('<meta name="robots" content="noindex">') == 1,
            "notice": src.count(NOTICE[lang]) == 1 + src.count("<form "),
        }
        main = src[src.index("<main"):src.index("</main>")]
        for label, href in want["links"]:
            if href == "existing control":
                ok = bool(re.search(rf"<button[^>]*data-consent-open>{re.escape(label)}</button>", main))
            else:
                ok = any(h == target(base, path, href) and text_of(t) == label
                         for h, t in re.findall(r'<a [^>]*?href="([^"]*)"[^>]*>(.*?)</a>', main, flags=re.S))
            got[f"link {label}"] = ok
        failed = [k for k, v in got.items() if not v]
        if failed:
            bad.append(f"{path or '/'}: {failed}")
        titles.append(want["title"])
        descs.append(want["description"])
        rows.append(f"| [`/{path}`]({ROOT_URL}{path}) | {want['title']} | {want['h1']} | {len(got) - len(failed)}/{len(got)} | "
                    f"{'PASS' if not failed else 'FAIL: ' + ', '.join(failed)} |")
    record("seo", f"{len(sheet)} pages match the page sheet: title, description, sharing tags, one H1, H2, H3, answer, links, "
           "canonical, alternates, lang, noindex, notice", not bad, bad[:6])
    record("seo", "titles and descriptions are unique", len(set(titles)) == len(set(descs)) == len(sheet) == 32)
    (TESTS / "url-table.md").write_text(
        "# URL test table\n\nGenerated by `python tests/run_tests.py`. Each page is checked against `page_sheet.json`.\n\n"
        "| URL | Title | H1 | Checks | Result |\n|---|---|---|---|---|\n" + "\n".join(rows) + "\n", encoding="utf-8")

    files = {str(f.relative_to(site_dir)): f.read_text(encoding="utf-8") for f in site_dir.rglob("*.html")}
    found = [f"{n}: {p}" for n, s in files.items() for p in REMOVED if re.search(p, text_of(s) + " ".join(re.findall(r'(?:href|content|alt|aria-label)="([^"]*)"', s)), re.I)]
    record("seo", "removed fees, claims, IDs and dead channels are gone from text, metadata and links", not found, found[:10])
    norm = lambda s: text_of(s).replace("\u00a0", " ")
    record("seo", "Professional Search still costs 1,290 PLN / 1 290 PLN",
           all("1,290 PLN" in norm(files[p]) for p in ("index.html", "professionals/index.html", "how-it-works/index.html"))
           and all("1 290 PLN" in norm(files[p]) for p in ("pl/index.html", "pl/praca/index.html", "pl/jak-to-dziala/index.html")))
    miss = [f"{pid}/{lang}" for pid in ("students", "parents", "professionals", "how") for lang in build.LANGS
            if text_of(files[site.path(pid, lang) + "index.html"]).count(SUPPORT[lang]) != 1]
    record("seo", "the exact support terms appear once on students, parents, professionals and process, EN + PL", not miss, miss)
    record("seo", "every page is noindex, including thanks and 404", all('name="robots" content="noindex"' in s for s in files.values()))
    robots = (site_dir / "robots.txt").read_text()
    record("seo", "no sitemap is published, and robots.txt neither blocks pages nor names one",
           not (site_dir / "sitemap.xml").exists() and "Disallow" not in robots and "Sitemap:" not in robots)
    cand = build.sitemap_xml(site, {})
    trial = build.sitemap_xml(site, {"students/": "2026-12-27"})
    refused = 0
    for wrong in ("students/?for=student", "students/#brief", "thanks/", "students"):
        try:
            build.sitemap_xml(site, {wrong: "2026-12-27"})
        except SystemExit:
            refused += 1
    record("seo", "sitemap candidate: empty with no approvals, absolute URLs, refuses parameters, fragments and noindex-only pages",
           "<loc>" not in cand and f"<loc>{ROOT_URL}students/</loc>" in trial and refused == 4)
    ld_bad = []
    for name, s in files.items():
        blocks = [json.loads(b) for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, flags=re.S)]
        kinds = [b["@type"] for b in blocks]
        if name == "404.html":
            continue
        want = ["WebPage"] + (["BreadcrumbList"] if 'class="crumbs"' in s else [])
        page_ok = kinds == want and blocks[0]["name"] == tags(s, "h1")[0] and blocks[0]["url"] in s \
            and f'<html lang="{blocks[0]["inLanguage"]}"' in s and all(b["@context"] == "https://schema.org" for b in blocks)
        if page_ok and len(blocks) == 2:
            trail = re.search(r'class="crumbs".*?</nav>', s, re.S)[0]
            page_ok = [i["name"] for i in blocks[1]["itemListElement"]] == tags(trail, "li") and \
                all(i["item"].startswith(ROOT_URL) for i in blocks[1]["itemListElement"])
        if not page_ok:
            ld_bad.append(f"{name}: {kinds}")
    record("seo", "JSON-LD: valid JSON, WebPage named like the visible H1, breadcrumbs only where the trail is visible, nothing else", not ld_bad, ld_bad[:5])


def browser_checks(browser, record, ctx, base, site_pages):
    c = ctx(browser, 1280, 900)
    p = c.new_page()
    preset_bad = []
    for path in ("/start/", "/pl/start/"):
        for who in ("student", "professional"):
            p.goto(f"{base}{path}?for={who}&utm_source=x")
            if p.evaluate("document.querySelector('[name=who]:checked').value") != who or "utm_source=x" not in p.url:
                preset_bad.append(path + who)
    record("seo", "?for=student and ?for=professional preselect on both start pages, UTMs untouched", not preset_bad, preset_bad)
    utm = [u for _, _, u in site_pages if "utm_" in " ".join(re.findall(r'href="([^"]*)"', p.request.get(u).text()))]
    record("seo", "no internal link carries a UTM", not utm, utm)
    frag_bad = []
    for path, frag in (("/students/", "brief"), ("/pl/studenci/", "brief"), ("/contact/", "whatsapp"), ("/pl/kontakt/", "whatsapp"),
                       ("/how-it-works/", "price"), ("/about/", "check-us"), ("/students/", "campus")):
        p.goto(f"{base}{path}#{frag}")
        p.wait_for_timeout(80)
        top = p.evaluate(f"document.getElementById('{frag}').getBoundingClientRect().top")
        if not 0 <= top < 900:
            frag_bad.append(f"{path}#{frag}: {top}")
    record("seo", "fragments land on their target, clear of the sticky header", not frag_bad, frag_bad)
    c.close()

    # JavaScript off or still loading: no form may post what someone typed
    c = ctx(browser, 1280, 900, js=False)
    p = c.new_page()
    sent = []
    p.on("request", lambda r: sent.append(r.url) if r.method == "POST" else None)
    p.goto(base + "/students/")
    p.fill("#brief [name=name]", "Synthetic")
    p.press("#brief [name=name]", "Enter")
    p.wait_for_timeout(200)
    record("seo", "without JavaScript no form can post: the submit button stays off",
           not sent and p.is_disabled("#brief .btn-submit") and p.url.endswith("/students/"), sent)
    c.close()

    # 1280 px at 200% zoom is a 640 px layout at double density; a reader must keep content and controls
    for label, w, h, kw in (("200% zoom", 640, 450, {"device_scale_factor": 2}), ("320 px", 320, 640, {})):
        bad = []
        c = ctx(browser, w, h, consent=False, **kw)
        p = c.new_page()
        for path in ("/students/", "/pl/studenci/"):
            p.goto(base + path)
            geo = p.evaluate("""() => { const b = document.querySelector('#consent').getBoundingClientRect();
                const r = document.querySelector('[data-consent=reject]').getBoundingClientRect();
                return {w: document.documentElement.scrollWidth, top: b.top, r: r.bottom, h: innerHeight}; }""")
            if geo["w"] > w or geo["top"] < 0 or geo["r"] > geo["h"]:
                bad.append(f"{path} {geo}")
            p.click("[data-consent=reject]")
            p.click(".menu-toggle")
            if not p.is_visible("#main-nav a"):
                bad.append(path + " menu")
            p.keyboard.press("Escape")
            p.click("a[href='#brief'][data-loc=hero]")
            p.wait_for_timeout(80)
            p.evaluate("localStorage.clear()")
        record("seo", f"{label}: consent overlay fits, menu opens, #brief works, nothing overflows", not bad, bad)
        c.close()
