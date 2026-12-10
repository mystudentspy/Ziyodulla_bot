from aiogram import types,filters,Router
rt = Router()
@rt.message(filters.Command("help"))
async def start_hand(msg: types.Message):
    await msg.answer("nima yordam kerak jiyan")


