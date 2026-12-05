import json
from bs4 import BeautifulSoup
import requests

BASE_URL = 'https://books.toscrape.com/'
PAGE_PATH_URL = 'catalogue/page-'


def get_pages_count() -> int:
    try:
        req = requests.get(BASE_URL, timeout=10)
    except Exception:
        print('Error: Нет подключения к сайту!')
        return 0
    soup = BeautifulSoup(req.text, 'html.parser')
    pager = soup.find('ul', class_='pager')
    if not pager:
        return 0
    page_str = pager.find('li', class_='current').text.strip().split()[-1]
    if page_str:
        return int(page_str)
    else:
        return 0


def main():
    books_data = []
    base = ''.join([
        BASE_URL, PAGE_PATH_URL
    ])

    page_count = 4
    if not page_count:
        return

    print(f'Перебор {page_count} страниц:')
    for page in range(1, page_count + 1):
        url = f'{base}{page}.html'

        try:
            req = requests.get(url, timeout=10)
        except Exception:
            print('Ошибка подключения к сайту')
            break

        soup = BeautifulSoup(req.content, 'html.parser')
        books = soup.select('article.product_pod')

        for book in books:
            title_tag = book.select_one('h3 a')
            title = title_tag['title'] if title_tag else 'Без названия'

            price_tag = book.select_one('p.price_color')
            if price_tag:
                price_text = price_tag.text.replace('£', '').replace('Â', '').strip()
                price = float(price_text)
            else:
                price = 0.0

            books_data.append({'title': title, 'price': price})
        print(f'Страниц обработано: {page}')

    books_data.sort(key=lambda item: item['price'])

    with open('books.json', 'w', encoding='utf-8') as file:
        json.dump(books_data, file, ensure_ascii=False, indent=4)

    print(f'Готово! Собрано книг: {len(books_data)}')


if __name__ == '__main__':
    main()