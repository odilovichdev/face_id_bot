from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

from settings import admins_list


statistics_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="✅ Bajarilgan"),
            KeyboardButton(text="❌ Bajarilmagan"),
        ],
        [KeyboardButton(text="⬅️ Orqaga")],  # qaytish tugmasi
    ],
    resize_keyboard=True
)

def get_main_keyboard(user_id: int):
    keyboard = [
        [KeyboardButton(text="🧑‍🦰 Face ID")],
        [KeyboardButton(text="❓ Muammo haqida")],
    ]

    # faqat adminlarga ko‘rinadi
    if user_id in admins_list:
        keyboard.append([KeyboardButton(text="📊 Statistika")])
        keyboard.append([KeyboardButton(text="📋 Muammolar ro‘yxati:")])

    return ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True)