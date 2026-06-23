import datetime
from datetime import date

from bs4 import BeautifulSoup

"""
                        TODO:
    Необходимо произвести полный рефакторинг кода.
    Список недостатков к устранению:
    1. Нарушение принципа единственной ответственности;
    2. Использование строки "%Y%m%d" вынести в константу;
    3. Риск двойных слэшей в f"{url}{href}" при склейке URL;
    4. split("oil_xls_")[1][:8] - выглядит хрупко,
    сломается при изменении формата, необходимо применить регулярные выражения.
    5. Нет валидации входных данных start_date > end_date;
    6. Неполная типизация данных, рекомендуется добавить type hints
"""


def parse_page_links(html: str, start_date: date, end_date: date, url: str):
    """
    Парсит ссылки на бюллетени с одной страницы:
    <a class="accordeon-inner__item-title link xls"
    href="/upload/reports/oil_xls/oil_xls_20240101_test.xls">link1</a>
    """
    results = []
    soup = BeautifulSoup(html, "html.parser")
    links = soup.find_all("a", class_="accordeon-inner__item-title link xls")
    upload_link = "/upload/reports/oil_xls/oil_xls_"
    for link in links:
        href = link.get("href")
        if not href:
            continue

        href = href.split("?")[0]
        if upload_link not in href or not href.endswith(".xls"):
            continue

        try:
            date_str = href.split("oil_xls_")[1][:8]
            file = datetime.datetime.strptime(date_str, "%Y%m%d").date()
            if start_date <= file <= end_date:
                u = href if href.startswith("http") else (
                    f"{url}{href}"
                    )
                results.append((u, file))
            else:
                print(f"Ссылка {href} вне диапазона дат")
        except Exception as e:
            print(f"Не удалось извлечь дату из ссылки {href}: {e}")

    return results
