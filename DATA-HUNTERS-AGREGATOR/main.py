import json
import exchange as ex
import parser as ps

ps.main()

exchange_rate = ex.get_rub_exchange()
print(f'\nТекущий курс: 1 GBP = {exchange_rate} RUB')

with open('books.json', 'r', encoding='utf-8') as file:
    books = json.load(file)

catalog = []
for book in books:
    price_gbp = book['price']
    price_rub = round(price_gbp * exchange_rate, 2)
    catalog.append({
        'title': book['title'],
        'price_gbp': price_gbp,
        'price_rub': price_rub,
    })

max_budget = float(input('Введите ваш максимальный бюджет (в рублях): '))

print(f'\nКниги стоимостью до {max_budget} RUB:')
found = False
for book in catalog:
    if book['price_rub'] <= max_budget:
        print(f"{book['title']} — £{book['price_gbp']} | {book['price_rub']} ₽")
        found = True

if not found:
    print('Подходящих книг под этот бюджет не нашлось.')
