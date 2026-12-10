from aiogram import types,filters,Router
rt = Router()
@rt.message(filters.Command("ism"))
async def start_hand(msg: types.Message):
    await msg.answer("ismim backend lekin meni yaratgan odamni ismmi Ziyodulla🤠\n")




