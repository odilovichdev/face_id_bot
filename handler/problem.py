import os
import openpyxl

from aiogram import Router, F
from aiogram.types import Message, FSInputFile, ReplyKeyboardRemove, CallbackQuery
from aiogram.fsm.context import FSMContext

from sqlalchemy import select, not_
from sqlalchemy.orm import Session

from loader import bot
from state import ProblemForm
from database.models import User
from settings import admins_list
from database.connect import get_db
from database.config import SessionLocal
from keyboards import (
    get_main_keyboard,
    get_issues_keyboard,
    get_issue_detail_keyboard,
    statistics_keyboard
)


router = Router()


# 📊 Statistika tugmasi
@router.message(F.text == "📊 Statistika")
async def start_problem(message: Message, state: FSMContext):
    await message.answer(
        "Statistika",
        reply_markup=statistics_keyboard
    )


# 📋 Muammolar ro‘yxati
@router.message(F.text == "📋 Muammolar ro‘yxati:")
async def show_statistics(message: Message):
    db: Session = next(get_db())
    result = db.execute(select(User).where(not_(User.is_active)))
    issues = result.scalars().all()
    db.close()

    if not issues:
        return await message.answer("❌ Hali muammolar yo‘q.")

    keyboard = get_issues_keyboard(issues, page=1)
    await message.answer("📋 Muammolar ro‘yxati:", reply_markup=keyboard)


# Sahifalash
@router.callback_query(F.data.startswith("page:"))
async def paginate_handler(callback: CallbackQuery):
    page = int(callback.data.split(":")[1])
    db: Session = next(get_db())
    result = db.execute(select(User).where(not_(User.is_active)))
    issues = result.scalars().all()
    db.close()

    markup = get_issues_keyboard(issues, page=page, per_page=5)
    await callback.message.edit_reply_markup(reply_markup=markup)
    await callback.answer()


# Muammo detali
@router.callback_query(F.data.startswith("issue:"))
async def issue_detail_handler(callback: CallbackQuery):
    issue_id = int(callback.data.split(":")[1])
    db = SessionLocal()
    issue = db.query(User).filter(User.id == issue_id).first()
    db.close()

    if not issue:
        await callback.answer("Muammo topilmadi ❌", show_alert=True)
        return

    text = (
        f"📝 <b>Muammo ID:</b> {issue.id}\n"
        f"👤 <b>Foydalanuvchi:</b> {issue.fullname}\n"
        f"⚡️ <b>Muammo:</b> {issue.problem}\n"
        f"📌 <b>Holat:</b> {'❌ Bajarilmagan'}"
    )

    await callback.message.edit_text(
        text,
        reply_markup=get_issue_detail_keyboard(issue.id),
        parse_mode="HTML"
    )
    await callback.answer()


# ✅ Bajarildi tugmasi
@router.callback_query(F.data.startswith("done:"))
async def mark_done(callback: CallbackQuery):
    issue_id = int(callback.data.split(":")[1])
    db: Session = next(get_db())
    issue = db.query(User).filter(User.id == issue_id).first()
    if issue:
        issue.is_active = True
        db.commit()
        text = (
            f"📝 <b>Muammo ID:</b> {issue.id}\n"
            f"👤 <b>Foydalanuvchi:</b> {issue.fullname}\n"
            f"⚡️ <b>Muammo:</b> {issue.problem}\n"
            f"📌 <b>Holat:</b> ✅ Bajarilgan"
        )
        await callback.message.edit_text(text, parse_mode="HTML")
    db.commit()
    db.refresh(issue)
    await callback.answer("✅ Muammo bajarilgan deb belgilandi")


# ❌ Bajarilmagan tugmasi
@router.callback_query(F.data.startswith("notdone:"))
async def mark_not_done(callback: CallbackQuery):
    issue_id = int(callback.data.split(":")[1])
    db: Session = next(get_db())
    issue = db.query(User).filter(User.id == issue_id).first()
    if issue:
        issue.is_active = False
        db.commit()
        text = (
            f"📝 <b>Muammo ID:</b> {issue.id}\n"
            f"👤 <b>Foydalanuvchi:</b> {issue.fullname}\n"
            f"⚡️ <b>Muammo:</b> {issue.problem}\n"
            f"📌 <b>Holat:</b> ❌ Bajarilmagan"
        )
        await callback.message.edit_text(text, parse_mode="HTML")
    db.commit()
    db.refresh(issue)
    await callback.answer("❌ Muammo bajarilmagan deb belgilandi")


# ❓ Muammo haqida tugmasi
@router.message(F.text == "❓ Muammo haqida")
async def start_problem(message: Message, state: FSMContext):
    await message.answer(
        "Iltimos, ism familiya sharifingizni yuboring ✍️",
        reply_markup=ReplyKeyboardRemove()
    )
    await state.set_state(ProblemForm.full_name)


# Ism familiya olish
@router.message(ProblemForm.full_name)
async def get_full_name(message: Message, state: FSMContext):
    await state.update_data(full_name=message.text)
    await message.answer("Rahmat! Endi muammoingizni yozib yuboring ✍️")
    await state.set_state(ProblemForm.problem)


# Muammo olish
@router.message(ProblemForm.problem)
async def get_problem(message: Message, state: FSMContext):
    data = await state.get_data()
    full_name = data.get("full_name")
    problem_text = message.text

    db: Session = next(get_db())
    user = User(
        fullname=full_name,
        problem=problem_text
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    db.close()

    # Adminlarga yuborish
    for admin in admins_list:
        await bot.send_message(
            admin,
            f"📩 Yangi muammo keldi:\n\n👤 {full_name}\n\n❓ {problem_text}"
        )

    # Userga xabar
    await message.answer(
        "Rahmat! Muammoingiz qabul qilindi ✅",
        reply_markup=get_main_keyboard(message.from_user.id)
    )

    await state.clear()
