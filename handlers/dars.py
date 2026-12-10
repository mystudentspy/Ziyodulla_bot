from aiogram import types,filters,Router
rt = Router()
@rt.message(filters.Command("dars"))
async def start_hand(msg: types.Message):
    await msg.answer("qanaqa darsga borasan ukam")