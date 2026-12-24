# vr_165_bot — расписание для классов 5–9

<a href="https://github.com/egor-ppetrov/vr_165_bot"><img src="https://img.shields.io/badge/Код-0B100D?style=flat-square&logo=github&logoColor=white" alt="Код"></a>
<a href="https://t.me/egor_ppetrov"><img src="https://img.shields.io/badge/Telegram-@egor_ppetrov-0B100D?style=flat-square&logo=telegram&logoColor=00FF41" alt="Telegram"></a>

Telegram-бот школьного расписания: ученики регистрируются по классу и каждый
день получают план мероприятий на завтра.

## Команды

| Команда | Что делает |
| :--- | :--- |
| `/start` | Регистрация: указать класс (5, 6, 7, 8 или 9) |
| `/ras` | План на завтра для вашего класса — сейчас |
| `/new` | Создать событие (только админ, пошаговая форма: название, класс, дата, время, место, ответственный) |
| `/stop` | Удалить себя из базы |

Дополнительно бот сам рассылает план на завтра каждый день в 13:03
(`aioschedule`) всем активным пользователям.

## Стек

`Python` `aiogram 2` `SQLite` `aioschedule`

- `main.py` — логика бота и FSM-форма создания события;
- `db.py` — слой доступа к SQLite;
- `Procfile` — запуск воркера: `python main.py`.

## Запуск

```bash
pip install -r requirements.txt
python main.py
```

> Токен бота должен задаваться переменной окружения (`BOT_TOKEN`), а не храниться в коде.
