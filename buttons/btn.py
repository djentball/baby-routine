from aiogram.types import (ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup)

main_kb = [
    [KeyboardButton(text='Заснув'),
     KeyboardButton(text='Прокинувся')],
    [KeyboardButton(text='Графік відключень'),
     KeyboardButton(text='Години відключень')],
    [KeyboardButton(text='Заміна підгузка')]
]

# inline_kb = [
#     [InlineKeyboardButton(text='Ліва', callback_data='left')],
#     [InlineKeyboardButton(text='Права', callback_data='right')]
# ]
diaper = [
    [InlineKeyboardButton(text='Так', callback_data='yes')],
    [InlineKeyboardButton(text='Ні', callback_data='no')]
]

main = ReplyKeyboardMarkup(keyboard=main_kb,
                           resize_keyboard=True,
                           input_field_placeholder='Зроби вибір')

# inline = InlineKeyboardMarkup(inline_keyboard=inline_kb)
diaper_inline = InlineKeyboardMarkup(inline_keyboard=diaper)
