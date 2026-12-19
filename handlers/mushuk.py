from aiogram import types, filters, Router
rt = Router()
@rt.message(filters.Command("mushuk"))
async def answer_photo_hand(msg: types.Message):
    await msg.answer_photo("https://www.google.com/imgres?q=cat%20mushuk%20photo&imgurl=https%3A%2F%2Fi.redd.it%2Fn5napwf8dych1.jpg&imgrefurl=https%3A%2F%2Fwww.reddit.com%2Fr%2FUzbekistan%2Fcomments%2F1uv509n%2Fmushuk_mushuk%2F&docid=sVrYbcTlz41jXM&tbnid=AbFKXjUe71KQoM&vet=12ahUKEwjQ8ITS0d6YAxU9SfEDHZLSHE4QnPAOegUIrAEQAA..i&w=3000&h=4000&hcb=2&ved=2ahUKEwjQ8ITS0d6YAxU9SfEDHZLSHE4QnPAOegUIrAEQAA")
    await msg.reply("mana senga yoqqan umitdaman 😀")