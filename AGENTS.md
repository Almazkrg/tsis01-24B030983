# Agent instructions

## Scope
A static three-language (kk, ru, en) personal website for a KBTU student. Files in `src/` are uploaded as they are to InfinityFree `htdocs`. No backend, no authentication, no build step.

## Commands
- Static checks: `python3 tests/check_site.py` (add `--release` before tagging)
- Local preview: `cd src && python3 -m http.server 8000`, then open http://localhost:8000
- Release: `git tag v1.0 && git push origin v1.0`; SHA via `git rev-parse v1.0`

## Conventions
- All visible text lives in `src/assets/content.js`; never hard-code text in `app.js` or HTML (except the English fallback title).
- Every key must exist in kk, ru and en.
- Required markers: `data-testid` lang-kk, lang-ru, lang-en, menu; `data-section` intro, education, subjects, activities, projects, plans, contact, privacy.
- `<html lang>` follows the selected language.
- Semantic HTML, visible focus, alt text on all images, no horizontal scroll at 375 px.
- HTTPS only; no external scripts, fonts or images; no `http://` URLs.
- Never commit secrets, phone numbers, addresses, grades, documents or private photos.
- Use truthful content only; do not invent achievements.
- Commit often with meaningful messages.

## Acceptance criteria
See `docs/requirements.csv` (AC-01 to AC-12) and `docs/tests.csv`. `python3 tests/check_site.py --release` must report 0 errors.

- Public repository: no secrets or private data.
- All hosting platforms, URLs and assets use HTTPS.
