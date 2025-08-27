from db.db import get_diaper_value, get_full_diaper_value
from db.reformat_db_out import seconds_to_str
from db.db_datetime import sum_sleep_quantity, get_sleep_quantity, get_day_sleep, get_night_sleep
import requests
from config.host_config import *


def send_telegram_message(parse_mode='None'):
    url = f'https://api.telegram.org/bot{TOKEN}/sendMessage'
    day = get_day_sleep()
    night = get_night_sleep()
    payload = {
            'chat_id': CHANEL_CHAT_ID,
            'text': f'Загальна кількість замінених: {get_diaper_value()+get_full_diaper_value()}\n'
                    f'Кількість повних: {get_full_diaper_value()}\n'
                    f'Загальний час сну: {seconds_to_str(sum_sleep_quantity())}\n'
                    f'Загальна кількість снів: {get_sleep_quantity()}\n'
                    f'Денний сон: {seconds_to_str(day)}\n'
                    f'Нічний сон: {night}',
            'parse_mode': parse_mode
    }
    response = requests.post(url, json=payload)
    print(f'Send message to chat: {payload["chat_id"]}\n'
          f'{response.status_code}')
    return response.json() if response.status_code == 200 else response.status_code


send_telegram_message()





