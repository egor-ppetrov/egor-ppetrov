# Forma — home workout PWA planner

<a href="https://egor-ppetrov.github.io/training/"><img src="https://img.shields.io/badge/Live%20demo-008F2B?style=flat-square&logo=githubpages&logoColor=white" alt="Live demo"></a>
<a href="https://github.com/egor-ppetrov/training"><img src="https://img.shields.io/badge/Code-0B100D?style=flat-square&logo=github&logoColor=white" alt="Code"></a>

**Live:** https://egor-ppetrov.github.io/training/

A static app published on GitHub Pages: a home-workout plan with a small closed
mini resistance band, exercise technique guides, a nutrition diary (calories
and macros), body measurements and an 11:00 reminder.

## What's inside

- daily workout plan for any date (the date card opens a calendar);
- exercise technique cards; the program is built around a small mini band for glutes and shoulder stabilizers;
- nutrition diary with a "portions — by eye" mode: pick a product's average portion whole or fractional;
- progress measurements; everything is stored only in the phone browser (`localStorage`).

## Reminders

GitHub Pages serves static files only, so it cannot send background push
notifications when the browser is fully closed:

- tap the bell in the app and allow notifications — they work while the PWA is open;
- for a reliable daily 11:00 reminder, tap "Download calendar reminder" and add the `.ics` file to your phone calendar (a repeating event with a notification).

Real background web-push would need a backend (e.g. Firebase or Supabase + edge functions).

## Publishing on GitHub Pages

1. Upload the whole folder (`index.html`, `app.js`, `styles.css`, `assets/`, …) to the root of a public repository.
2. **Settings → Pages → Build and deployment → Deploy from a branch**.
3. Pick the `main` branch and the `/ (root)` folder, then **Save**.
4. In 1–3 minutes GitHub shows a link like `https://<username>.github.io/<repo>/`.
5. Open it on your phone and choose "Add to Home Screen" / Install app.

## Stack

`HTML` `CSS` `JavaScript` `PWA` `localStorage` `GitHub Pages`

---

## Русская версия

# «Форма» — мобильный PWA-план тренировок

Статическое приложение для GitHub Pages: план домашних тренировок с маленькой
замкнутой мини-резинкой, техника упражнений, дневник питания (калории и БЖУ),
замеры и напоминание на 11:00.

**Живой сайт:** https://egor-ppetrov.github.io/training/

### Что внутри

- план тренировки на любой день (карточка даты открывает календарь);
- техника упражнений; программа рассчитана на маленькую мини-резинку для ягодиц и стабилизации плеч;
- дневник питания с режимом «Порциями — на глаз»: средняя порция продукта выбирается целой или дробной;
- замеры прогресса; все данные хранятся только в браузере телефона (`localStorage`).

### Напоминания

GitHub Pages хранит только статические файлы и не может сам отправлять фоновый
push, когда телефон/браузер полностью закрыты:

- в приложении нажми на колокольчик и разреши уведомления: они работают, когда PWA открыто;
- для надёжного ежедневного уведомления в 11:00 нажми «Скачать напоминание для календаря» и добавь `.ics` в календарь телефона (повторяющееся событие с уведомлением).

Настоящий фоновый web-push потребует серверной части, например Firebase или Supabase + edge functions.

### Публикация на GitHub Pages

1. Загрузи всё содержимое папки (`index.html`, `app.js`, `styles.css`, `assets/` и т.д.) в корень публичного репозитория.
2. **Settings → Pages → Build and deployment → Deploy from a branch**.
3. Выбери ветку `main`, папку `/ (root)` и нажми **Save**.
4. Через 1–3 минуты GitHub покажет ссылку вида `https://<логин>.github.io/<репозиторий>/`.
5. Открой её на телефоне и выбери «Добавить на экран Домой» / Install app.

### Стек

`HTML` `CSS` `JavaScript` `PWA` `localStorage` `GitHub Pages`
