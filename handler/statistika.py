import os
import openpyxl

from aiogram import Router, F
from sqlalchemy import select
from sqlalchemy.orm import Session
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, FSInputFile

from database.models import User
from database.connect import get_db
from keyboards import statistics_keyboard

router = Router()

# Muammo haqida tugmasi
@router.message(F.text == "📊 Statistika")
async def start_problem(message: Message, state: FSMContext):
    await message.answer(
        "Statistika",
        reply_markup=statistics_keyboard
    )


@router.message(F.text == "✅ Bajarilgan")
async def done_statistics(message: Message):

    db: Session = next(get_db())
    result = db.execute(select(User).where(User.is_active == True))
    issues = result.scalars().all()
    db.close()

    if not issues:
        return await message.answer("✅ Hozircha bajarilgan muammolar yo‘q.")

    # Fayl yaratish
    # Excel fayl nomi
    filename = "done_issues.xlsx"

    # Excel fayl yaratish
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Bajarilgan muammolar"

    # Sarlavhalar
    ws.append(["#", "Fullname", "Muammo", "Holati"])

    # Ma'lumotlarni yozish
    for idx, issue in enumerate(issues, start=1):
        ws.append([idx, issue.fullname, issue.problem, "✅ Bajarilgan"])

    # Faylni saqlash
    wb.save(filename)

    # Faylni admin'ga yuborish
    file = FSInputFile(filename)
    await message.answer_document(file)
    await message.answer(f"{len(issues)} muammo hal qilingan!")

    # Xohlasang, yuborgandan keyin faylni o‘chirib tashlasa ham bo‘ladi
    os.remove(filename)
    await message.answer(
        "Statistika",
        reply_markup=statistics_keyboard
    )


@router.message(F.text == "❌ Bajarilmagan")
async def done_statistics(message: Message):

    db: Session = next(get_db())
    result = db.execute(select(User).where(User.is_active == False))
    issues = result.scalars().all()
    db.close()

    if not issues:
        return await message.answer("✅ Barcha muammo hal qilingan.")

    # Fayl yaratish
    # Excel fayl nomi
    filename = "x_issues.xlsx"

    # Excel fayl yaratish
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Bajarilgan muammolar"

    # Sarlavhalar
    ws.append(["#", "Fullname", "Muammo", "Holati"])

    # Ma'lumotlarni yozish
    for idx, issue in enumerate(issues, start=1):
        ws.append([idx, issue.fullname, issue.problem, "❌ Bajarilmagan"])

    # Faylni saqlash
    wb.save(filename)

    # Faylni admin'ga yuborish
    file = FSInputFile(filename)
    await message.answer_document(file)
    await message.answer(f"{len(issues)} muammo hal qilinmagan!")

    # Xohlasang, yuborgandan keyin faylni o‘chirib tashlasa ham bo‘ladi
    os.remove(filename)
    await message.answer(
        "Statistika",
        reply_markup=statistics_keyboard
    )
