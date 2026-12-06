# Testing, security and quality

Traceability: each AC maps to a test in tests.csv (T-01 to T-12); T-13 to T-18 are additional checks and the retest of T-06.

## Automated checks and manual results
- 18 tests: 17 PASS and 1 historical FAIL (T-06). PASS includes author-reported results for T-07, T-17 and T-18; those three are not independently verified.
- 23 original screenshots in docs/evidence/.
- Chrome and Microsoft Edge. Original screenshots show Chrome DevTools at 400 px; 375 px results were reported by the author, with no separate screenshots.
- AI-assisted hosted checks verified T-04, T-09, T-11, T-14 and link attributes for T-10. See t04_t09_live_browser.txt and t10_t11_t14_live_browser.txt.
- Static checker: see docs/evidence/t16_release_check_current.txt for the most recent actual output. The original 14-error run is retained in t16_release_check.png.

## Manual user testing
T-17: the author reported all requested checks completed. Participant initials, date of the individual session, device, duration and specific remarks were not supplied. This is self-reported, not independently observed. See author_confirmation.txt.

## Defects and corrections
| Defect | Found by | Fix | Test |
| --- | --- | --- | --- |
| Mobile menu header was semi-transparent; underlying text showed through | Author screenshots | Header background changed to a solid colour in style.css; retest T-18 | T-06 FAIL; T-18 author-reported PASS |

## HTTPS, input validation, secrets, authentication, failure handling and backup
- HTTPS: HTTP navigation reached the HTTPS public site; all observed asset URLs were HTTPS.
- Input validation: no forms; lang is accepted only if kk, ru or en.
- Secrets: Git history searched case-insensitively for password, token, secret and api_key. No credentials found in the matched lines (checked 2026-12-06).
- Authentication: none; has_auth is false.
- Failure handling: storage errors caught; an unknown lang uses a saved valid language or the default.
- Backup: source in Git and public GitHub repository.
- CSP not implemented (R-05). The hosting service may add a verification parameter and separate host-level mechanisms.
