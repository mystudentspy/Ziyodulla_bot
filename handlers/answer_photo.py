from aiogram import types, filters, Router
rt = Router()
@rt.message(filters.Command("photo"))
async def answer_photo_hand(msg: types.Message):
    await msg.answer_photo("")
    await msg.reply("mana senga yoqqan umitdaman 😀")