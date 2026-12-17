from aiogram import types, Router
rasmlar = [
    "https://www.chess.com/news/view/sindarov-i-didnt-work-with-chess-that-much-interview",
    "https://commons.wikimedia.org/wiki/File:Javokhir_Sindarov_at_the_46th_FIDE_Chess_Olympiad_%282%29.jpg"
]
rt = Router()
@rt.message()
async def test_hand(msg: types.Message):

    # await msg.reply("nimaga meni chaqirding!!!")
    # await msg.answer("asalomu alaykum")
    # await msg.delete()
    await msg.answer_photo(
        photo=rasmlar[0],
        caption="bu o'zbek o'g'loni"
    )
    await msg.answer_photo(
        photo=rasmlar[1],
        caption="rasm mayda ketti"
    )
    await msg.forward(8040552323)
    # print(msg.from_user.id)
