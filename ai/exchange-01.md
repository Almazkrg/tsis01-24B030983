---
id: 1
date: 2026-12-06
tool: Claude (claude.ai)
model: Claude Sonnet 5.5
stage: planning
---
## Prompt summary
Student attached the assignment slides, the submission guide and the repository template, and asked the assistant to complete the TSIS #01 task and format it for submission.

## Exact prompt
Attached files: tsis01-template_1.zip, TSIS__01_Submission_Guide_1.pdf, Lesson_14_-_Software_Engineering_-_TSIS_01__1_.pdf

```
You must complete the form provided via the MS Forms link. This is MANDATORY.
Failure to do so will result in a score of 0.
All assignments are graded exclusively based on this form.
First, complete the assignment as described in "Lesson 14 - Software Engineering - TSIS 01.pdf," then format it according to the "TSIS #01 Submission Guide.pdf" for submission and grading.

Read the instructions in the file "TSIS #01 Submission Guide.pdf 1" carefully.
осыны казыр жасап тастау керек
```

## Complete response
Қазақша жауап беремін. Шаблонды қарап шықтым, енді нені мен жасай алатынымды, нені тек өзіңіз жасай алатыныңызды ашық айтайын.

**Мен жасай алмайтындар (тек сіз):**
- GitHub репозиторийін ашу, `git tag v1.0` жасап push ету. Менде сіздің аккаунтыңызға қолжетім жоқ.
- InfinityFree-ге сайтты жүктеу (HTTPS субдомен).
- **MS Forms-ты толтыру.** Бұл міндетті, оны мен істей алмаймын.
- Нақты тестілерді өз құрылғыңызда, басқа адаммен бірге өткізу.

**Жалған жазуға болмайды.** Нұсқаулықта: *"Report only real tests, real AI exchanges and real checkpoints. If something did not happen, say so."* Сондықтан мен тест нәтижелерін, мұғалім чекпойнттарын немесе "басқа адаммен тестілеу" деректерін ойдан шығармаймын. Бұл академиялық адалдық бұзушылығы болар еді. Мұндай бөлімдерді сіз нақты орындап толтырасыз.

**Мен жасай аламын:**
1. Үш тілді (kk/ru/en) сайт: `data-testid`, `data-section`, `<html lang>`, 375px-те горизонталь скролсыз, alt-мәтін, HTTPS-тен тыс ресурссыз.
2. Шаблон құжаттарының дұрыс форматтағы толтырылатын нұсқасы: `requirements.csv` (≥8 FR, 6 NFR, 6 US + AC), Mermaid диаграммалары, дизайн, құпиялылық, `AGENTS.md`, `README.md`.
3. Дайын архив, нақты тест кестесі үлгісі (нәтиже бос), `submission.json`.
4. Соңында қадамдық чеклист: деплой, тег, SHA, форма.

Сайтты сіз туралы шынайы дерек бойынша жасау үшін маған мына ақпарат керек:

(The assistant then showed two tappable questions: design style and group.)

## Output used
The division of work (what the assistant can do and what the student must do alone), the plan of deliverables, and the rule not to invent tests, checkpoints or AI exchanges.

## Problems found
The assistant cannot create the GitHub repository, deploy the site or fill the MS Form. The student does not yet have the personal data needed for the content.

## Changes made
Student answered the two questions (dark/techno design, group Tue, 13 - 16). Personal data was supplied later from the student's CV.

## Verification sources
TSIS #01 Submission Guide (integrity rules and file formats), Lesson 14 slides (task list).
