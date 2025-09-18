from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.client.default import DefaultBotProperties

from settings import TOKEN


bot = Bot(token=TOKEN)
dp = Dispatcher(storage=MemoryStorage(),default=DefaultBotProperties(parse_mode=ParseMode.HTML))


__all__ = ['dp', 'bot'] 
