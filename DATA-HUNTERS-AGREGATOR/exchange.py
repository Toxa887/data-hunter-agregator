import requests

BASE_URL = 'https://er-api.com'

CURRENCY = 'GBP'


def get_rub_exchange(currency: str = CURRENCY) -> float:
  response = requests.get(BASE_URL + currency, timeout=10)
  response.raise_for_status()

  data = response.json()
  return data['rates']['RUB']
