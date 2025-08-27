from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, FSInputFile

from config import user


start_router = Router()

@start_router.message(CommandStart())
async def start(message: Message):
    user['id'] = message.from_user.id
    user['name'] = message.from_user.full_name

    photo = FSInputFile('static_files/discovery-shopping-mall.jpg')
    await message.answer_photo(photo=photo, caption=f'''{user.get('hello')}\nЧто бы перейти в магазин нажмите команду /market''')
