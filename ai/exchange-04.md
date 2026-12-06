---
id: 4
date: 2026-12-06
tool: Claude (claude.ai)
model: Claude Sonnet 5.5
stage: debugging
---
## Prompt summary
Student ran the local preview server and pasted the terminal log. The site did not show; the log showed the server was started in the wrong folder.

## Exact prompt
```
PS D:\tsis01-24B030983> python -m http.server 8000
Serving HTTP on :: port 8000 (http://[::]:8000/) ...
::1 - - [06/Dec/2026 16:14:08] "GET / HTTP/1.1" 200 -
::1 - - [06/Dec/2026 16:14:09] code 404, message File not found
::1 - - [06/Dec/2026 16:14:09] "GET /favicon.ico HTTP/1.1" 404 -
::1 - - [06/Dec/2026 16:14:10] "GET / HTTP/1.1" 200 -
```

## Complete response
Сервер дұрыс іске қосылмаған. Сіз оны репозиторийдің түбірінен (`D:\tsis01-24B030983`) іске қостыңыз, сондықтан `GET /` сайтты емес, папкалар тізімін көрсетіп тұр. `200` кодының өзі сайт ашылды дегенді білдірмейді.

**Түзету:** серверді `src` папкасынан іске қосыңыз.

1. Терминалда **Ctrl+C** басып, серверді тоқтатыңыз.
2. Іске қосыңыз:
   ```powershell
   cd D:\tsis01-24B030983\src
   python -m http.server 8000
   ```
3. Браузерде http://localhost:8000 ашып, **Ctrl+F5** басыңыз.

Енді сайт көрінуі керек: қараңғы фон, терминал панелі, KK/RU/EN батырмалары.

`favicon.ico 404` қатесіне алаңдамаңыз. Браузер өздігінен сұрайтын ескі файл, ал біз иконканы `favicon.svg` арқылы қостық, сондықтан ол сайтқа әсер етпейді.

Бұл `src` папкасынан іске қосу тек жергілікті тексеруге қатысты. InfinityFree-ге жүктегенде де `src` **ішіндегі** файлдар (`index.html`, `assets/`) `htdocs` ішіне түсуі керек, `src` папкасының өзі емес.

## Output used
The instruction to start the server from the `src` folder, and the rule that the contents of `src/` (not the folder itself) go into htdocs.

## Problems found
The server was started from the repository root, where there is no index.html, so the log showed a directory listing (200) and a missing favicon.ico (404). A second, earlier bug in the same project was found by the assistant's own browser test (wrong key `t.panel` instead of `t.intro.panel`, see exchange 2).

## Changes made
No code change. The student restarted the server from `src` and the site displayed. The favicon.ico 404 was judged harmless because the page declares `assets/favicon.svg`.

## Verification sources
The student's terminal log and the working page at http://localhost:8000; later the deployed site over HTTPS.
