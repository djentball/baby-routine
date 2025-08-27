from aiogram.types import Message
from aiogram.utils.markdown import hbold
import emoji

from buttons import btn
from formating.border import border
from formating.time_template import get_current_time


async def send_message(message: Message) -> None:
    t = hbold(get_current_time())
    msg = f'{message.text}\n{t}'
    smile = handle_emoji(message.text)
    await message.answer(smile)
    await message.answer(border(msg), reply_markup=btn.main)
    await message.delete()


def handle_emoji(text: str) -> str:
    variation_dict = {'Заснув': emoji.emojize(':sleeping_face:'),
                      'Прокинувся': emoji.emojize(':alien_monster:'),
                      'Поїв': emoji.emojize(':fork_and_knife_with_plate:'),
                      'Заміна підгузка': emoji.emojize(':soap:'),
                      'Прикорм':  emoji.emojize(':face_savoring_food:')}
    return str(variation_dict.get(text))




