import asyncio, logging
from aiogram import Bot, Dispatcher
from config.settings import token
from handlers.start import rt as start
from handlers.ism import rt as ism
from handlers.help import rt as help
from handlers.dars import rt as dars
from handlers.reply import rt as reply
from handlers.delete import rt as delete
from handlers.answer_photo import rt as answer_photo
# from handlers.pinned_message import rt as pinned_message
from handlers.jj import rt as jj
dp = Dispatcher()


async def main():
    bot = Bot(token)
    dp.include_routers(
        ism,
        start,
        help,
        dars,
        reply,
        delete,
        answer_photo,
        jj
    )
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())

