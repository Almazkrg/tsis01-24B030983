---
id: 6
date: 2026-12-06
tool: Claude (claude.ai)
model: Claude Sonnet 5.5
stage: review
---
## Prompt summary
With about one hour left the student asked the assistant to prepare the AI records and to say what to write in the personal documents. The assistant ran an agentic review of the code against requirements, security, accessibility and maintainability, measured what it could, and applied the fixes it recommended. The student then had to confirm each decision (see docs/05_ai_review.md).

## Exact prompt
```
сен ии ларды жасап бер мен өз сөзмди жасайын 1 сағат қалды маған не жазу керек айтшы
```

## Complete response
(The assistant worked through tool calls first, then wrote this report into the repository. The chat message only summarized it; the full review is below.)

### Review of src/index.html, assets/app.js, assets/style.css, assets/content.js, tests/check_site.py

Checked and found acceptable:
- Colour contrast measured with the WCAG formula: body text 16.3:1, muted text 7.9:1 (on page) and 7.2:1 (on panel), accent 10.8:1, button text on accent 10.4:1. All above 4.5:1.
- External links open with `rel="noopener noreferrer"`; all URLs are https; no third-party scripts, fonts or images; no inline scripts.
- `<html lang>`, title and meta description change with the language; language buttons have `aria-pressed`; reduced-motion is respected; storage access is wrapped in try/catch; the `?lang=` value is accepted only for kk, ru, en.
- Text is separated from presentation; `tests/check_site.py` verifies the same keys exist in all three languages.

Findings and recommendations:
1. Mobile menu: the header background was semi-transparent, so page text showed through the open menu. Fix: solid background. (Found from the student's screenshots 8-10 in exchange 3.)
2. `<noscript>` message is English only. Fix: show it in all three languages.
3. The skip link points to `#main`, but `<main>` is not focusable, so keyboard focus may not move. Fix: `tabindex="-1"` on `<main>` and no outline for it.
4. Navigation links are about 32 px tall; a 44 px touch target is recommended. Suggested: 44 px everywhere.
5. Suggested: add a Content-Security-Policy meta tag (`default-src 'self'`).
6. Suggested: add Open Graph/Twitter meta tags and consider a framework/build step for maintainability.

Verification run by the assistant after applying fixes (headless Chromium, 375 px wide): first Tab press focuses the skip link; Enter moves focus to `main`; open-menu links are 44 px tall; header background is solid rgb(11, 15, 23); no horizontal scroll (scrollWidth 375); no page errors; `python3 tests/check_site.py` shows 0 errors.

## Output used
Findings 1, 2, 3 as proposed; finding 4 in a reduced form (mobile menu only); findings 5 and 6 not used.

## Problems found
Finding 5 cannot be tested on the free host from the development environment, and a too-strict CSP could break the page if the host adds its own scripts. Finding 6 adds scope and an external image for no requirement.

## Changes made
style.css: solid header background; `main:focus {outline:none}`; `.nav a` min-height 2.75rem inside the max-width 759px block. index.html: `tabindex="-1"` on main; trilingual noscript text.

## Verification sources
WCAG 2.x contrast formula, Playwright run at 375 px, `python3 tests/check_site.py`, the student's screenshots in docs/evidence/.
