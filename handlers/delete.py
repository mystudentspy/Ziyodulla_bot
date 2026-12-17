from aiogram import types, filters, Router
rt = Router()
@rt.message(filters.Command("delete"))
async def delete_hand(msg: types.Message):
    await msg.delete()
    await msg.answer("xabaringiz ochirildi!")
