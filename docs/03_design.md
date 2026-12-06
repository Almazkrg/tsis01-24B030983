# Design

## Sitemap and wireframes
- Sitemap: [diagrams/sitemap.mmd](diagrams/sitemap.mmd)
- Desktop and mobile wireframes: [diagrams/wireframes.md](diagrams/wireframes.md)

## UML diagrams
- Sequence (language switching): [diagrams/sequence_language_switch.mmd](diagrams/sequence_language_switch.mmd)
- Component: [diagrams/components.mmd](diagrams/components.mmd)

## Architecture and page structure
Static single page. `index.html` holds structure and markers (`data-section`, `data-testid`). `assets/content.js` holds all text for three languages. `assets/app.js` renders text into the page. `assets/style.css` holds presentation. No server code, no database.

## Navigation
Anchor links to eight sections in a sticky header. Below 760 px the links open from a menu button (`data-testid="menu"`); the language buttons stay visible. A skip link comes first in tab order.

## Language switching
Three buttons (`lang-kk`, `lang-ru`, `lang-en`) call `setLang()`. It stores the choice, re-renders all text, and sets `<html lang>`, the title and the meta description. Start language: `?lang=` parameter, then stored choice, then English. The buttons exist once in the header, so they are on every page of this one-page site.

## Storage
Only `localStorage` key `site-lang`. Reads and writes are wrapped in try/catch so the site works when storage is blocked. No cookies, no server storage.

## Design decisions and trade-offs
1. **One page with anchors instead of several pages.**
   Gain: one header, one language state, simpler testing, fast. Cost: longer scroll; each section is not a separate URL for sharing.
2. **Text in a JavaScript file rendered at runtime instead of three HTML copies.**
   Gain: one structure to maintain, translations stay aligned and are checked automatically (`tests/check_site.py`). Cost: content needs JavaScript, and search engines may index it less well. A `<noscript>` message explains this.
3. **No framework and no external fonts or scripts.**
   Gain: tiny size, no supply-chain or licensing risk, works on free hosting. Cost: fewer ready-made components; more hand-written CSS.

## Reused components
None. System font stack only (no files bundled). See LICENSES.md.
