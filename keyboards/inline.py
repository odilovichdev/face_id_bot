from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder


def get_issue_detail_keyboard(issue_id: int):
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="✅", callback_data=f"done:{issue_id}"),
            InlineKeyboardButton(text="❌", callback_data=f"notdone:{issue_id}")
        ]
    ])


def get_issues_keyboard(issues, page: int = 1, per_page: int = 5):
    builder = InlineKeyboardBuilder()
    start = (page - 1) * per_page
    end = start + per_page
    current_issues = issues[start:end]

    for issue in current_issues:
        builder.row(
            InlineKeyboardButton(
                text=f"{issue.fullname} - {issue.problem[:15]}...",
                callback_data=f"issue:{issue.id}"
            )
        )

    # pagination tugmalari
    nav_buttons = []
    if page > 1:
        nav_buttons.append(
            InlineKeyboardButton(text="⬅️ Oldingi", callback_data=f"page:{page-1}")
        )
    if end < len(issues):
        nav_buttons.append(
            InlineKeyboardButton(text="➡️ Keyingi", callback_data=f"page:{page+1}")
        )

    if nav_buttons:
        builder.row(*nav_buttons)

    return builder.as_markup()
