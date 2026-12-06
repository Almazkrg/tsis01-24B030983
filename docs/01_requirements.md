# Requirements baseline

Full list with IDs: [requirements.csv](requirements.csv) (17 FR/NFR, 7 US, 12 AC).

## Target audience
Course teachers and graders, internship recruiters, fellow students and future classmates. Readers speak Kazakh, Russian or English and often use a phone.

## User goals
- Quickly learn who the author is, what and where they study, and what they have built.
- Read everything in their own language (KK, RU, EN) without losing their place.
- Contact the author through a safe channel.

## Scope
One static, three-language, responsive page with eight sections: intro, education, subjects, activities, projects, plans, contact, privacy. Plain HTML, CSS and JavaScript. No framework, no build step, no backend.

## Constraints
- Free hosting only (InfinityFree free subdomain, HTTPS). No purchases.
- Individual work; the author must explain every line.
- Public repository: no secrets or private data.
- Deadline: 6 December 2026, 23:59 (UTC+5).

## Risks
| Risk | Impact | Mitigation |
| --- | --- | --- |
| Generated text contains untrue claims | High | Author reviews every sentence; `[TODO]` check blocks release |
| Kazakh letters render wrongly or translation is misleading | High | `<meta charset=utf-8>`, system fonts with Cyrillic, native-speaker review, test T-03 |
| Hosting or HTTPS problems on the free subdomain | Medium | Deploy early, test T-13, T-14 |
| Oversharing personal data | High | Classification in 02_content_privacy.md |
| Too similar to another student's site | High | Own content, own layout; no shared prompts or code |

## Exclusions
Login or authentication (`has_auth` is false), blog, CMS, contact form, analytics, cookies, private photos.

## Backlog and iterations
| Iteration | Items | Status |
| --- | --- | --- |
| 1 | FR-01 to FR-06, FR-09, NFR-01 to NFR-04, NFR-06, NFR-07 | Implemented in the first iteration; exact teacher feedback not recorded |
| 2 | FR-07, FR-08, FR-10, NFR-05 | Implemented in the second iteration; exact teacher feedback not recorded |

### What changed after each supervision checkpoint
The author reported that the checkpoints were completed. Exact dates, teacher comments and changes attributable to each checkpoint were not supplied; see docs/08_checkpoints.md. The documented project changes include real CV content, the dark design, spelling consistency, a solid mobile header, keyboard accessibility and deployment.
