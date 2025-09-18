from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext

from keyboards import get_main_keyboard

router = Router()


@router.message(F.text == "⬅️ Orqaga")
async def back_handler(message: Message):
    keyboard = get_main_keyboard(message.from_user.id)
    await message.answer(
        "Assalomu alaykum! Tanlang 👇",
        reply_markup=keyboard
    )


@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    keyboard = get_main_keyboard(message.from_user.id)
    await message.answer(
        "Assalomu alaykum! Tanlang 👇",
        reply_markup=keyboard
    )

