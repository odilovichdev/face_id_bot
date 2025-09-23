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


# 📊 Statistika tugmasi
@router.message(F.text == "📊 Statistika")
async def start_problem(message: Message, state: FSMContext):
    await message.answer(
        "Statistika",
        reply_markup=statistics_keyboard
    )


# ✅ Bajarilgan
@router.message(F.text == "✅ Bajarilgan")
async def done_statistics(message: Message):
    db: Session = next(get_db())
    result = db.execute(select(User).where(User.is_active))
    issues = result.scalars().all()
    db.close()

    if not issues:
        return await message.answer("✅ Hozircha bajarilgan muammolar yo‘q.")

    filename = "done_issues.xlsx"
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Bajarilgan muammolar"

    ws.append(["#", "Fullname", "Muammo", "Holati"])
    for idx, issue in enumerate(issues, start=1):
        ws.append([idx, issue.fullname, issue.problem, "✅ Bajarilgan"])

    wb.save(filename)

    file = FSInputFile(filename)
    await message.answer_document(file)
    await message.answer(f"{len(issues)} muammo hal qilingan!")
    os.remove(filename)

    await message.answer("Statistika", reply_markup=statistics_keyboard)


# ❌ Bajarilmagan
@router.message(F.text == "❌ Bajarilmagan")
async def undone_statistics(message: Message):  # 👈 nomini o'zgartirdim
    db: Session = next(get_db())
    result = db.execute(select(User).where(not User.is_active))  # 👈 == False o'rniga not
    issues = result.scalars().all()
    db.close()

    if not issues:
        return await message.answer("✅ Barcha muammo hal qilingan.")

    filename = "x_issues.xlsx"
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Bajarilmagan muammolar"

    ws.append(["#", "Fullname", "Muammo", "Holati"])
    for idx, issue in enumerate(issues, start=1):
        ws.append([idx, issue.fullname, issue.problem, "❌ Bajarilmagan"])

    wb.save(filename)

    file = FSInputFile(filename)
    await message.answer_document(file)
    await message.answer(f"{len(issues)} muammo hal qilinmagan!")
    os.remove(filename)

    await message.answer("Statistika", reply_markup=statistics_keyboard)
