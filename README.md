# TSIS #01 personal website

## Student
TODO: full name, Student ID, group Tue, 13 - 16

## Links
- Website: TODO https://<subdomain>.freedev.app
- Repository: TODO https://github.com/<user>/tsis01-<StudentID>
- Release tag: `v1.0`

## Scope
Three-language (Kazakh, Russian, English) static personal website: intro, education, subjects, activities, projects, plans, contact, privacy. Responsive for desktop and mobile. No login.

## How to run
```
cd src
python3 -m http.server 8000     # open http://localhost:8000
python3 tests/check_site.py     # from the repository root
```
Deploy: upload the contents of `src/` to `htdocs` in the InfinityFree File Manager.

## Repository map
- `src/` website files (as uploaded to htdocs); text in `src/assets/content.js`
- `docs/` requirements, privacy, design, testing, AI review, deployment, reflection, checkpoints, CSV sources, diagrams, evidence
- `ai/` AI exchange records
- `submission/` files for the course submission
- `tests/check_site.py` automated checks
- `AGENTS.md`, `LICENSES.md`, `submission.json`

> This repository is public. Never commit passwords, tokens, test logins or private data.
> Every hosting platform and public URL used in this project must work over HTTPS.
