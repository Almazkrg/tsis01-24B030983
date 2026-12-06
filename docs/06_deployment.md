# Deployment and launch

## Hosting platforms
InfinityFree (free hosting, free subdomain) and GitHub (public source).

## Public URL
https://almaz.infinityfreeapp.com

## Release tag
Target tag: v1.0. After committing and pushing the final package, create and push the tag, then run `git rev-parse v1.0` to obtain the exact SHA for MS Forms. A tagged commit cannot include its own hash without changing that hash.

## Launch date
2026-12-06.

## Screenshots
- docs/evidence/t01_ru_home_400px.png (Russian mobile, 400 px)
- docs/evidence/t03_t15_kk_desktop_lang_xx.png (Kazakh desktop)
- docs/evidence/t13_second_browser_en.png (English desktop, Edge)
- docs/evidence/t06_menu_en_defect.png (original menu defect)
- docs/evidence/t08_contact_en.png (contact)
- docs/evidence/t10_github_link.png and t10_telegram_link.png (contact destinations)

## Checks on hosted site
Chrome and Edge loaded the deployed site. In Chrome the three language switches, keyboard focus, HTTPS assets and the opaque header were observed. The T-06 historical defect was fixed. T-07 and T-18 passed according to the author's general confirmation; separate 375 px evidence is not supplied.

## Hosting limitations
InfinityFree may add ?i=... during browser verification. The site requires JavaScript for its content, has no contact form (GitHub and Telegram are used), and has no CSP yet.
