import sys
import asyncio
import logging

from handler import (
    start, 
    face_id,
    problem,
    statistika
   ) 
from loader import dp, bot


async def main():

    # routerlarni ulash
    dp.include_router(start.router)
    dp.include_router(face_id.router)
    dp.include_router(problem.router)
    dp.include_router(statistika.router)

    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())