from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, KeyboardButtonPollType


reply_keyboard = ReplyKeyboardMarkup(keyboard=[
    [
        KeyboardButton(text='Товар №1'),
        KeyboardButton(text='Товар №2'),
    ],
    [
        KeyboardButton(text='Товар №3'),
        KeyboardButton(text='Товар №4'),
    ],
]) 
