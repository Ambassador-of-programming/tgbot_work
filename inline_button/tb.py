from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


tb1_button = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(
    text = 'Купить товар №1', 
    callback_data='tovar1'
),
    ]
]
)
