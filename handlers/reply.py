from aiogram import types, filters, Router
rt = Router()
@rt.message(filters.Command("reply"))
async def start_hand(msg: types.Message):
    await msg.reply("nima gap")
