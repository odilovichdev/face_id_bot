from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.types import ReplyKeyboardRemove

from loader import bot
from state import FaceIDForm
from settings import admins_list
from keyboards import get_main_keyboard

router = Router()


# Face ID tugmasi
@router.message(F.text == "🧑‍🦰 Face ID")
async def face_id_handler(message: Message, state: FSMContext):
    await message.answer("Iltimos, ism familiya sharifingizni yuboring ✍️",
                         reply_markup=ReplyKeyboardRemove())
    await state.set_state(FaceIDForm.full_name)


# Ism familiya sharifni olish
@router.message(FaceIDForm.full_name)
async def process_full_name(message: Message, state: FSMContext):
    await state.update_data(full_name=message.text)
    await message.answer("Rahmat! Endi surat yuboring 📸")
    await state.set_state(FaceIDForm.photo)


# Rasm olish
@router.message(FaceIDForm.photo, F.photo)
async def process_photo(message: Message, state: FSMContext):
    photo_id = message.photo[-1].file_id
    data = await state.get_data()

    full_name = data.get("full_name")

    # Ma'lumotlarni adminlar ga yuborish
    for admin_id in admins_list:
        await bot.send_message(
            admin_id,
            f"👤 Yangi Face ID ma'lumotlari:\n\nIsm familiya: {full_name}"
        )
        await bot.send_photo(admin_id, photo=photo_id)

    # Userga xabar
    await message.answer("Ma’lumotlaringiz qabul qilindi ✅", reply_markup=get_main_keyboard(message.from_user.id))
    await state.clear()

# Agar foydalanuvchi noto‘g‘ri fayl yuborsa
@router.message(FaceIDForm.photo)
async def wrong_file(message: Message):
    await message.answer("Faqat surat yuboring 📸")