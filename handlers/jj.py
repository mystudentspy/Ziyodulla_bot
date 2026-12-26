from aiogram import types,filters,Router, F
rt = Router()
@rt.message(F.caption)
async def delete_hand(msg:types.Message):
    await msg.answer("siz caption yubordingiz")

@rt.message(F.photo)
async def delete_hand(msg:types.Message):
    await msg.answer("siz rasm yubordingiz")

@rt.message(F.location)
async def delete_hand(msg:types.Message):
    await msg.answer("siz lakatsiya yubordingiz")

@rt.message(F.audio)
async def delete_hand(msg:types.Message):
    await msg.answer("siz ovozli xabar yubordingiz")

@rt.message(F.video_note)
async def delete_hand(msg:types.Message):
    await msg.answer("siz dumoloq video yubordingiz")

@rt.message(F.dice)
async def delete_hand(msg:types.Message):
    await msg.answer("siz dice yubordingiz")

@rt.message(F.stiker)
async def delete_hand(msg:types.Message):
    await msg.answer("siz  yubordingiz")

@rt.message(F.game)
async def delete_hand(msg:types.Message):
    await msg.answer("siz gamr yubordingiz")









