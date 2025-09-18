from aiogram.fsm.state import StatesGroup, State


class ProblemForm(StatesGroup):
    full_name = State()
    problem = State()


__all__ = ["ProblemForm"]