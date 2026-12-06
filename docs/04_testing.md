# Testing, security and quality

Traceability: every AC in `requirements.csv` maps to a test in `tests.csv` (T-01 to T-12; T-13 to T-17 are extra).

## Automated checks
- `python3 tests/check_site.py --release` (markers, alt text, https-only, three-language key parity, CSV rules).
- TODO: paste the real output and date of your last run. Optional: run an accessibility checker (for example Lighthouse in Chrome) and record the score.

## Manual user testing
TODO: name (or initials) of the other person, date, device and browser, what they were asked to do, what went wrong, what they said. Write only what really happened.

## Defects and corrections
| Defect | Found by | Fix | Test |
| --- | --- | --- | --- |
| TODO: real defects only | | | |

## HTTPS, input validation, secrets, authentication, failure handling, backup
- HTTPS: TODO confirm the InfinityFree URL opens with https:// and has no mixed content (T-14).
- Input validation: the site has no forms or user input; the only input is the `?lang=` parameter, accepted only if it is kk, ru or en.
- Secrets: none in the code; TODO run a history search before tagging (for example `git log -p | grep -i -E "password|token|secret"`).
- Authentication: not implemented (`has_auth` is false).
- Failure handling: storage errors are caught; unknown `?lang=` falls back to the default (T-15).
- Backup: source in Git and GitHub; TODO keep one local copy of the final `src/` folder.
