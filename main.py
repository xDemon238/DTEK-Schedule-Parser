import os
import time
import requests
from datetime import datetime
from dotenv import load_dotenv
from modules.dtek_token import get_csrf_session

load_dotenv()

# --- НАСТРОЙКИ ---
AJAX_URL = "https://www.dtek-dnem.com.ua/ua/ajax"
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
CITY = os.getenv("CITY")
STREET = os.getenv("STREET")
# Если указано несколько групп через запятую (например, GPV1.1,GPV1.2)
GROUPS_TO_CHECK = [g.strip() for g in os.getenv("GROUPS_TO_CHECK", "").split(",") if g.strip()]

if not TELEGRAM_TOKEN or not TELEGRAM_CHAT_ID:
    raise ValueError("ОШИБКА: TELEGRAM_TOKEN или TELEGRAM_CHAT_ID не найдены в файле .env!")
if not CITY or not STREET or not GROUPS_TO_CHECK:
    raise ValueError("ОШИБКА: CITY, STREET или GROUPS_TO_CHECK не найдены в файле .env!")


def send_telegram_msg(text):
    """Отправляет сообщение в Telegram."""
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": text,
        "parse_mode": "HTML"
    }
    try:
        response = requests.post(url, data=payload)
        return response.json()
    except Exception as e:
        print(f"[-] Ошибка отправки в TG: {e}")


def fetch_schedule_data():
    session, headers = get_csrf_session()
    payload = {
        "method": "getHomeNum",
        "data[0][name]": "city", "data[0][value]": CITY,
        "data[1][name]": "street", "data[1][value]": STREET,
        "data[2][name]": "updateFact", "data[2][value]": time.strftime("%d.%m.%Y %H:%M")
    }
    try:
        res = session.post(AJAX_URL, headers=headers, data=payload).json()
        if not res.get('result'):
            session, headers = get_csrf_session()
            res = session.post(AJAX_URL, headers=headers, data=payload).json()
        return res.get('fact', {}).get('data', {})
    except Exception as e:
        print(f"[-] Ошибка запроса: {e}")
        return None


def format_hour_row(hour, code):
    """Форматирует строку графика."""
    mapping = {
        "no": ("🔴", "ВЫКЛ", "◼️◼️◼️◼️◼️◼️◼️◼️◼️◼️"),
        "yes": ("🟢", "ВКЛ ", "◻️◻️◻️◻️◻️◻️◻️◻️◻️◻️"),
        "first": ("🟡", "0/30", "◼️◼️◼️◼️◼️◻️◻️◻️◻️◻️"),
        "second": ("🟡", "30/0", "◻️◻️◻️◻️◻️◼️◼️◼️◼️◼️"),
    }

    icon, status, bar = mapping.get(code, ("⚪", "??? ", "          "))

    start_h = hour - 1
    end_h = hour if hour < 24 else 0
    time_range = f"{start_h:02d}:00 - {end_h:02d}:00"

    sp = "\u00A0"

    row = f"{icon}{sp * 12}{time_range} {status}{sp * 12}{icon}\n"
    row += f"{sp}--- [{bar}]---"
    return row


def generate_messages(fact_data, group_name):
    """Сборка сообщения."""
    messages = []
    for day_ts, groups in fact_data.items():
        readable_date = datetime.fromtimestamp(int(day_ts)).strftime("%d.%m.%Y")

        day_lines = [f"------ График на {readable_date} (Группа {group_name}) ------"]

        schedule = groups.get(group_name, {})
        if not schedule:
            day_lines.append(f"[!] Данные для группы {group_name} отсутствуют.")
        else:
            for h in range(1, 25):
                day_lines.append(format_hour_row(h, schedule.get(str(h))))

        day_lines.append(f"------ График на {readable_date} ------")
        messages.append("\n".join(day_lines))

    return messages


def main():
    print("[+] Запуск сбора данных...")
    raw_data = fetch_schedule_data()

    if not raw_data:
        send_telegram_msg("❌ Ошибка: Не удалось получить данные от ДТЭК")
        return

    for target_group in GROUPS_TO_CHECK:
        messages = generate_messages(raw_data, target_group)
        for text in messages:
            send_telegram_msg(text)
            time.sleep(1)

    print("[+] Готово! Сообщения отправлены.")
    time.sleep(3)


main()