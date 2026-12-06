# AI workflow and agentic review

## Context given to the agent
The agent had the assignment slides, the submission guide, the repository template, the student's CV, and the full repository (requirements.csv, AGENTS.md, src/ files, tests.csv and the student's test screenshots). Constraints: static site, three languages, HTTPS only, no private data, free hosting.

Full review text: [ai/exchange-06.md](../ai/exchange-06.md). Every finding was checked by running the page in a browser at 375 px and by running `python3 tests/check_site.py`.

## Review findings
| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | Make the header background solid so page text does not show through the open mobile menu | accepted | Real defect seen in screenshots 8-10; one-line fix | src/assets/style.css (`.top`), tests T-06 (FAIL) and T-18 (retest) |
| R-02 | Show the `<noscript>` message in Kazakh, Russian and English | accepted | A visitor without JavaScript sees nothing else; cheap to fix | src/index.html (noscript) |
| R-03 | Make `<main>` focusable (`tabindex="-1"`) so the skip link moves keyboard focus | accepted | Accessibility; checked in a browser: Tab selects the skip link, Enter moves focus to main | src/index.html, src/assets/style.css (`main:focus`), test T-11 |
| R-04 | Make all navigation links 44 px high | corrected | Needed for tapping in the mobile menu, but would loosen the compact desktop header, so applied only in the mobile menu | src/assets/style.css (`.nav a` in the max-width 759px block), measured 44 px at 375 px |
| R-05 | Add a Content-Security-Policy meta tag | rejected | Cannot be tested on the free host in the time left; a strict policy could break the page if the host adds scripts. The site already has no inline or third-party scripts, and check_site.py fails on external or http:// assets | tests/check_site.py; listed in known limitations |
| R-06 | Add Open Graph/Twitter tags and move to a framework/build step | rejected | Not needed by any requirement; adds an external image, complexity and more code to explain | requirements.csv (scope: no framework, no build step), docs/03_design.md decision 3 |

## Student confirmation
The mobile-menu, focus and language changes are reflected in the repository. The author reported the checks completed. AI-assisted verification independently confirmed the opaque header and keyboard focus on the hosted desktop site; exact 375 px evidence was not supplied. CSP remains a documented limitation.
