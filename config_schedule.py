import requests
from config.host_config import *


def send_telegram_message(parse_mode='None'):
    url = f'https://api.telegram.org/bot{TOKEN}/sendMessage'
    payload = {
        'chat_id': '-4035216554',
        'text': 'hi',
        'parse_mode': parse_mode
    }
    response = requests.post(url, json=payload)
    print(response.status_code)
    return response.json() if response.status_code == 200 else response.status_code


def send_telegram_sticker():

    url = f'https://api.telegram.org/bot{TOKEN}/sendSticker'
    payload = {
        'chat_id': '-4035216554',
        'sticker': 'CAACAgIAAxkBAAEKZKZlEohsnNVuseiEqWoFz-Q31-h_7AACiwIAAladvQr3tGImDY878zAE'
    }
    response = requests.post(url, json=payload)
    print(response.status_code)
    return response


send_telegram_sticker()




