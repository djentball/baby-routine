from datetime import datetime

from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from aiogram.utils.markdown import hbold

from db.db import increment_value, get_diaper_value, get_full_diaper_value
from db.db_datetime import insert_start_date, update_end_date, sleep_quantity, sum_sleep_quantity, get_last_id, \
    get_sleep_quantity, get_night_sleep, get_day_sleep, get_staying_awake_time
from db.reformat_db_out import seconds_to_str
from formating.time_template import *
from handlers.handler_templates import send_message
from buttons.btn import main, diaper_inline
from hoe.send_disconnect_hours import HourParser
from hoe.send_photo_hoe import ImageParser
router = Router()


@router.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    await message.reply(f"Hello, {hbold(message.from_user.full_name)}", reply_markup=main)


@router.message(F.text.startswith("Заснув"))
async def sleep(message: Message) -> None:
    insert_start_date('sleep', datetime.now())
    stay_awake = get_staying_awake_time()
    await send_message(message)
    if stay_awake:
        await message.answer(f'Не спав: {stay_awake}')


@router.message(F.text.startswith("Прокинувся"))
async def woke_up(message: Message) -> None:
    update_end_date(datetime.now(), get_last_id())
    await send_message(message)
    quantity = sleep_quantity(get_last_id())
    if quantity in [None, 'None']:
        quantity = time_difference(get_desired_time(2, 0), get_current_time())
    await message.answer(f'Час сну: {quantity}')


@router.message(F.text.startswith("Заміна"))
async def diaper(message: Message) -> None:
    await send_message(message)
    await message.answer('Є шо?', reply_markup=diaper_inline)


# @router.message(F.text.startswith("Прикорм"))
# async def eating(message: Message) -> None:
#     await send_message(message)
#
#
#
# @router.message(F.text.startswith("Поїв"))
# async def eating(message: Message) -> None:
#     await send_message(message)


# @router.callback_query(F.data == 'left')
# async def inline_button(callback_query: CallbackQuery):
#     await callback_query.message.edit_reply_markup(reply_markup=None)
#     await callback_query.message.answer('Ліва')
#     await callback_query.message.delete()
#
#
# @router.callback_query(F.data == 'right')
# async def inline_button(callback_query: CallbackQuery):
#     await callback_query.message.edit_reply_markup(reply_markup=None)
#     await callback_query.message.answer('Права')
#     await callback_query.message.delete()


@router.message(F.text.startswith("Графік"))
async def graphic(message: Message) -> None:
    parser = ImageParser()
    images = parser.get_images()
    await message.delete()
    if images:
        for url in images:
            await message.answer_photo(url)
    else:
        await message.answer('Графіки відсутні')


@router.message(F.text.startswith("Години"))
async def disconnect_hours(message: Message) -> None:
    hours = HourParser()
    await message.delete()
    await message.answer(hours.final())


@router.callback_query(F.data == 'yes')
async def inline_button_yes(callback_query: CallbackQuery):
    increment_value('full_diaper')
    await callback_query.message.edit_reply_markup(reply_markup=None)
    await callback_query.message.answer('Так')
    await callback_query.message.delete()


@router.callback_query(F.data == 'no')
async def inline_button_no(callback_query: CallbackQuery):
    increment_value('diaper')
    await callback_query.message.edit_reply_markup(reply_markup=None)
    await callback_query.message.answer('Ні')
    await callback_query.message.delete()


@router.message(Command('id'))
async def chat_id(message: Message):
    await message.reply(str(message.chat.id))


@router.message(Command('diaper'))
async def diaper_statistic(message: Message):
    await message.reply(f'Загальна кількість: {get_diaper_value() + get_full_diaper_value()}\n'
                        f'Кількість повних: {get_full_diaper_value()}')


@router.message(Command('sleeping'))
async def diaper_statistic(message: Message):
    sums = sum_sleep_quantity(days=0)
    day = get_day_sleep(days=0)
    night = get_night_sleep(days=0)
    text = f'Загальний час сну: {seconds_to_str(sums)}\n' \
           f'Загальна кількість снів: {get_sleep_quantity(days=0)}\n' \
           f'Денний сон: {seconds_to_str(day)}\n' \
           f'Нічний сон: {night}\n'
    try:
        await message.reply(text)
    except:
        await message.reply('Error')
