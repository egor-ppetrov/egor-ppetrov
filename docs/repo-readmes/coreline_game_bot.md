# CORELINE — tower defense inside Telegram

<a href="https://github.com/egor-ppetrov/coreline_game_bot"><img src="https://img.shields.io/badge/Code-0B100D?style=flat-square&logo=github&logoColor=white" alt="Code"></a>
<a href="https://t.me/egor_ppetrov"><img src="https://img.shields.io/badge/Telegram-@egor_ppetrov-0B100D?style=flat-square&logo=telegram&logoColor=00FF41" alt="Telegram"></a>

A tactical tower-defense game inside Telegram: the bot and the mini app are
packed into a single `bot.js` file — webhook server logic plus a Canvas game.

## Gameplay

- 6 themed floors and 30 campaign sectors;
- each sector is about holding the core through 5 waves, with a boss every fifth sector;
- 7 defense systems: Pulse, Rail, Turret, Wave, Cryo, Drone and Missile;
- abilities: freeze (EMP), strike that hits everyone, Overdrive ×2 speed and the role skill;
- 5 commander roles, a shop and permanent technology upgrades;
- enemy types: infantry, scouts, armor, splitters, jammers and the control-point boss.

## Stack

`JavaScript` `Canvas` `Telegram WebApp API` `Bot API` `Workers KV`

## Running it

You need a bot token and a public webhook URL that `bot.js` is deployed to.
The mini app opens from the bot in fullscreen mode.

---

## Русская версия

# CORELINE — tower-defense в Telegram

Тактическая игра внутри Telegram: бот и мини-приложение (Mini App) собраны в
одном файле `bot.js` — серверная webhook-логика и игра на Canvas.

### Механики

- 6 тематических этажей и 30 секторов кампании;
- каждый сектор — удержание ядра в течение 5 волн, на каждом пятом секторе — босс;
- 7 оборонительных систем: импульс, рельса, турель, волна, крио, дрон, ракета;
- способности: заморозка (EMP), удар по всем, overdrive ×2 и навык роли;
- 5 ролей командира, магазин и постоянные улучшения технологий;
- типы врагов: пехота, разведчики, броня, делители, глушители и контрольная точка.

### Стек

`JavaScript` `Canvas` `Telegram WebApp API` `Bot API` `Workers KV`

### Запуск

Для работы нужны токен бота и публичный webhook-адрес, на который деплоится
`bot.js`. Мини-приложение открывается из бота в полноэкранном режиме.
