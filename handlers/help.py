from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message

from config import user


help_router = Router()

@help_router.message(Command('help'))
async def help_command(message: Message):
    await message.answer(text=f'''ты нажал на команду помощь {user.get('id')}''')