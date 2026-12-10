from aiogram import types, filters, Router
rt = Router()
@rt.message(filters.Command("bot"))
async def start_hand(msg: types.Messeage):
    await msg.answer("ffgkd")














