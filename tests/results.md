# Test results

Run: 2026-12-27 06:10 · 96 checks · **96 passed, 0 failed** · 27 s


## seo

| Result | Check | Detail |
|---|---|---|
| PASS | 32 pages match the page sheet: title, description, sharing tags, one H1, H2, H3, answer, links, canonical, alternates, lang, noindex, notice |  |
| PASS | titles and descriptions are unique |  |
| PASS | removed fees, claims, IDs and dead channels are gone from text, metadata and links |  |
| PASS | Professional Search still costs 1,290 PLN / 1 290 PLN |  |
| PASS | the exact support terms appear once on students, parents, professionals and process, EN + PL |  |
| PASS | every page is noindex, including thanks and 404 |  |
| PASS | no sitemap is published, and robots.txt neither blocks pages nor names one |  |
| PASS | sitemap candidate: empty with no approvals, absolute URLs, refuses parameters, fragments and noindex-only pages |  |
| PASS | JSON-LD: valid JSON, WebPage named like the visible H1, breadcrumbs only where the trail is visible, nothing else |  |
| PASS | ?for=student and ?for=professional preselect on both start pages, UTMs untouched |  |
| PASS | no internal link carries a UTM |  |
| PASS | fragments land on their target, clear of the sticky header |  |
| PASS | without JavaScript no form can post: the submit button stays off |  |
| PASS | 200% zoom: consent overlay fits, menu opens, #brief works, nothing overflows |  |
| PASS | 320 px: consent overlay fits, menu opens, #brief works, nothing overflows |  |

## content

| Result | Check | Detail |
|---|---|---|
| PASS | banned-word / caps / !!! lint passes on en.yml and pl.yml |  |
| PASS | every [[…]] token is resolved in the output |  |
| PASS | no lorem / TODO text in the output |  |
| PASS | CHECKLIST.md matches the 0 placeholder keys found on pages |  |
| PASS | CHECKLIST.md lists every CONFIG item |  |
| PASS | style.css under 40 KB (34 KB) |  |
| PASS | site.js under 25 KB (20 KB) |  |
| PASS | one h1 per page, no skipped heading levels |  |
| PASS | SHOW_PLACEHOLDER_HIGHLIGHTS=False: no highlight markup or labels in the output |  |
| PASS | hidden mode: sentences around empty FILL IN items still read correctly |  |

## links

| Result | Check | Detail |
|---|---|---|
| PASS | site/: every internal href returns 200 (43 unique paths) |  |
| PASS | site/: every #anchor target exists |  |
| PASS | site/: external links are well-formed |  |
| PASS | site/: every PL/EN switch points to the same page_id in the other language |  |
| PASS | site/: hreflang en, pl and x-default on every page |  |
| PASS | site/: <html lang> matches the page language |  |
| PASS | site/: every root-relative URL starts with the base path / |  |
| PASS | base path /doorstep/: every internal href returns 200 (43 unique paths) |  |
| PASS | base path /doorstep/: every #anchor target exists |  |
| PASS | base path /doorstep/: external links are well-formed |  |
| PASS | base path /doorstep/: every PL/EN switch points to the same page_id in the other language |  |
| PASS | base path /doorstep/: hreflang en, pl and x-default on every page |  |
| PASS | base path /doorstep/: <html lang> matches the page language |  |
| PASS | base path /doorstep/: every root-relative URL starts with the base path /doorstep/ |  |

## a11y

| Result | Check | Detail |
|---|---|---|
| PASS | axe-core: zero serious or critical violations on 34 pages × 2 viewports | {} |
| PASS | axe-core: moderate/minor findings (informational) | {'moderate:landmark-unique': 8, 'moderate:landmark-complementary-is-top-level': 4} |

## keyboard

| Result | Check | Detail |
|---|---|---|
| PASS | first Tab focuses the skip link |  |
| PASS | skip link moves focus to <main> |  |
| PASS | home: Tab reaches the students door card |  |
| PASS | door card opens /students/ with Enter |  |
| PASS | students: 'Send my dates' jumps to the inline form |  |
| PASS | empty submit by keyboard moves focus to the error summary |  |
| PASS | valid keyboard submit without a backend says nothing was sent |  |
| PASS | focus is visible on every element reached by Tab |  |
| PASS | mobile: no focused element is hidden behind the sticky header or action bar |  |

## consent

| Result | Check | Detail |
|---|---|---|
| PASS | all pages and 404: no Google request and no cookie before a choice |  |
| PASS | all pages and 404: GTM-54QLQVBD loads exactly once after an opt-in, GA4 is never loaded directly |  |
| PASS | no GTM noscript iframe (it would load without consent) |  |
| PASS | banner shows on the first visit |  |
| PASS | Reject: stored with a date, kept across pages and reloads, no request, no cookie, no event queued |  |
| PASS | 'Cookie settings' reopens the banner and moves focus to it |  |
| PASS | opting in later loads GTM once, without a replay of earlier clicks |  |
| PASS | UTMs stay in the address when GTM loads on the landing page |  |
| PASS | consent defaults to denied; only analytics_storage is ever granted, before GTM starts |  |
| PASS | accepting twice does not load GTM twice |  |
| PASS | acceptance is remembered on the next page |  |
| PASS | withdrawal: page reloads without GTM, GA cookies deleted, no closing hit sent |  |
| PASS | withdrawal also switches analytics off in other open tabs |  |
| PASS | going back after a withdrawal does not bring analytics back |  |
| PASS | settings: maps only loads the map and no GTM |  |
| PASS | settings: analytics only loads GTM and no map |  |
| PASS | a choice stored under the old wording is asked again |  |
| PASS | exactly one English hero link matches the GTM selector, labelled 'Send my dates' |  |
| PASS | no other page carries that selector, Polish included |  |
| PASS | site code never sends student_dates_click itself |  |
| PASS | hero click: one student_dates_click, no second data-layer event, address ends in #brief |  |
| PASS | no student_dates_click from #brief on load, the submit button, other links or the Polish page |  |
| PASS | form contents never reach a Google request or the data layer |  |

## interact

| Result | Check | Detail |
|---|---|---|
| PASS | mobile menu opens, closes with Esc and returns focus |  |
| PASS | partners disclosure opens inside the mobile menu |  |
| PASS | desktop partners disclosure opens, closes with Esc, focus returns |  |
| PASS | FAQ <details> opens and pushes faq_open |  |
| PASS | copy-link copies the page URL and pushes share_copy |  |
| PASS | map facade loads nothing until clicked, then injects a titled Google Maps iframe |  |
| PASS | plain 'Open in Google Maps' link is present |  |
| PASS | empty submit: error summary shown and focused, inline errors linked by aria-describedby |  |
| PASS | form_error carries only form_id and field_count |  |
| PASS | ?for=parent preselects 'My child' on /start/ |  |
| PASS | UTMs from the landing page are carried into hidden form fields |  |
| PASS | referring persona page preselects 'Who is searching' (professional) |  |
| PASS | valid submit posts to the endpoint and redirects to /thanks/?form=search |  |
| PASS | generate_lead pushed with form_id, persona, lang and no personal data |  |
| PASS | submission includes hidden fields (form_id, utm_*, referrer) and the honeypot |  |
| PASS | consent banner does not cover the sticky action bar |  |
| PASS | JS off: navigation visible, forms have action/method/required, map link works |  |
| PASS | GSAP loads when motion is allowed; revealed content ends fully visible |  |
| PASS | prefers-reduced-motion: GSAP is not loaded |  |

## layout

| Result | Check | Detail |
|---|---|---|
| PASS | no horizontal overflow at 320, 390, 768, 1024, 1280 and 1440 px |  |
| PASS | tap targets ≥ 44px on mobile (buttons, links styled as targets, form controls) |  |
| PASS | Polish diacritics render in all three fonts (latin-ext files load on /pl/) |  |
| PASS | document.fonts.check passes for ąćęłńóśźż in every family |  |
