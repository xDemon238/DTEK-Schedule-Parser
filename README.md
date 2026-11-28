# DTEK Schedule Parser

A script that gets the actual power outage schedule from the DTEK website and sends it to Telegram as an hourly chart.

This is the first version. It was replaced by [DTEK-Bot](https://github.com/xDemon238/DTEK-Bot), which takes the schedule from the public Yasno API.

## Features

- Gets a CSRF token and cookies through headless Chrome (Selenium), then calls the site's AJAX endpoint with `requests`.
- Opens a fresh session and retries if the token has expired.
- Schedule for the address and the outage groups set in `.env`.
- Hourly chart with text progress bars: power on, off, or off for the first or second half of the hour.
- One Telegram message per day and group, sent through the Bot API.

## Tech stack

- Python 3.10+
- Selenium and webdriver-manager: headless Chrome
- requests: HTTP requests
- python-dotenv: settings from `.env`

## Project structure

```text
DTEK-Schedule-Parser/
├── main.py              Request, chart and Telegram messages
├── modules/
│   └── dtek_token.py    Headless Chrome: CSRF token and cookies
└── requirements.txt
```

## How it was made

I wrote it with a lot of help from an AI assistant.
