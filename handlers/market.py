from aiogram import Router, F
from aiogram.types import FSInputFile, Message, CallbackQuery
from aiogram.filters import Command
from config import user
from keyboard.market_kb import reply_keyboard
from inline_button.tb import tb1_button


market_router = Router()

@market_router.message(Command('market'))
async def market(message: Message):
    await message.answer(text=f'''Добро пожаловать {user.get('name')} в наш магазин''', 
        reply_markup=reply_keyboard)
    
@market_router.message(F.text == 'Товар №1')
async def t1(message: Message):
    await message.answer(text='Вы хотите купить товар номер 1?', reply_markup=tb1_button)

@market_router.callback_query(F.data == 'tovar1')
async def t1_inline(callback: CallbackQuery):
    pass