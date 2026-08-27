import requests
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

URL_PAGE = "https://www.dtek-dnem.com.ua/ua/shutdowns"


def get_csrf_session():
    """
    Запускает Selenium, получает CSRF токен и cookies,
    возвращает сессию requests с установленными cookies и headers.
    """
    chrome_options = Options()
    chrome_options.add_argument("--headless=new")
    ua = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    chrome_options.add_argument(f"user-agent={ua}")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)

    try:
        print("[*] Подключение к сайту ДТЭК за токеном...")
        driver.get(URL_PAGE)

        csrf_token = driver.execute_script("""
            var m = document.querySelector('meta[name="_csrf-dtek-dnem"]') || 
                    document.querySelector('meta[name="csrf-token"]');
            return m ? m.getAttribute('content') : null;
        """)

        if not csrf_token:
            raise Exception("CSRF токен не найден.")

        print(f"[+] Токен получен: {csrf_token[:15]}...")

        session = requests.Session()
        for cookie in driver.get_cookies():
            session.cookies.set(cookie['name'], cookie['value'])

    finally:
        driver.quit()

    headers = {
        "Accept": "application/json, text/javascript, */*; q=0.01",
        "X-Requested-With": "XMLHttpRequest",
        "X-CSRF-Token": csrf_token,
        "User-Agent": ua,
        "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
        "Origin": "https://www.dtek-dnem.com.ua",
        "Referer": URL_PAGE
    }

    return session, headers