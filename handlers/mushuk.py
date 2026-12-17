from aiogram import types, filters, Router
rt = Router()
@rt.message(filters.Command("mushuk"))
async def answer_photo_hand(msg: types.Message):
    await msg.answer_photo("https://www.google.com/imgres?q=cat%20photo&imgurl=https%3A%2F%2Fstatic.vecteezy.com%2Fsystem%2Fresources%2Fthumbnails%2F063%2F229%2F109%2Fsmall%2Fblack-and-white-portrait-cool-cat-wearing-stylish-sunglasses-and-a-collar-looking-sophisticated-neutral-background-free-photo.jpg&imgrefurl=https%3A%2F%2Fwww.vecteezy.com%2Ffree-photos%2Fstylish-cat&docid=KshMYyITwPiFQM&tbnid=e0MkDUzgin6Y0M&vet=12ahUKEwjIupOe1dmYAxUGRp8JHTCuFmcQnPAOegUIogMQAA..i&w=350&h=350&hcb=2&ved=2ahUKEwjIupOe1dmYAxUGRp8JHTCuFmcQnPAOegUIogMQAA")
    await msg.reply("mana senga yoqqan umitdaman 😀")