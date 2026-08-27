# DTEK Schedule Parser & Telegram Notifier 

Парсер фактических графиков отключения электроэнергии ДТЭК электросети с автообходом защиты Cloudflare/CSRF и отправкой визуализированного расписания в Telegram.

## Features

- Автоматическое прохождение защиты и получение динамического CSRF-токена через Headless Chrome
- Сохранение сессии и cookies для работы с защищенными AJAX-эндпоинтами ДТЭК
- Получение актуальных данных отключений по адресу и конкретной группе
- Наглядная визуализация почасового графика отключений в виде текстовых прогресс-баров
- Отправка сформированных сообщений в Telegram-чат
- Конфигурация через файлы окружения без хардкода учетных данных

## Tech Stack

- Python 3.11+
- Selenium & Webdriver Manager (обход антибот-систем и сбор токенов)
- Requests (асинхронные HTTP-запросы)
- Python-dotenv (управление переменными окружения)

## Installation & Usage

1. Клонируйте репозиторий:
   `git clone https://github.com/xDemon238/DTEK-Schedule-Parser`
   `cd dtek-schedule-parser`

2. Установите зависимости:
   `pip install -r requirements.txt`

3. Создайте файл `.env` в корне проекта и заполните своими данными:
   `TELEGRAM_TOKEN=your_bot_token`
   `TELEGRAM_CHAT_ID=your_chat_id`
   `CITY=`
   `STREET=`
   `GROUPS_TO_CHECK=GPV1.1`

4. Запустите парсер:
   `python main.py`

## Project Structure
```text
DTEK Schedule Parser/
├── .env
├── .gitignore
├── main.py
├── requirements.txt
└── modules/
    └── dtek_token.py