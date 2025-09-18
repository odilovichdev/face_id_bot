from aiogram.fsm.state import StatesGroup, State

# State lar
class FaceIDForm(StatesGroup):
    full_name = State()
    photo = State()

__all__ = ["FaceIDForm"]