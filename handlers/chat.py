from aiogram import types,filters,Router
rt = Router()
@rt.message(filters.Command("aniqla"))
async def start_hand(msg:types.Message):
    xabar = msg.chat
    id = xabar.id
    username = xabar.username
    if xabar.type == "private":
        n = "siz lichkadasiz\n"
        ism = xabar.first_name
        if xabar.last_name:
            familya = xabar.last_name
        else:
            familya = "Rahmatullayev"
        n += f"id: {id}\n"
        n += f"username: @{username}\n"
        n += f"ism: {ism}\n"
        n += f"familya: {familya}\n"
    else:
        n = "siz guruhdasiz\n"
        title = xabar.title
        n += f"id: {id}\n"
        n += f"username: @{username}\n"
        n += f"guruh nomi: {title}\n"
    await msg.answer(n)
