import os, asyncio, logging
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = int(os.environ["CHAT_ID"])
DUMP_DIR = os.environ.get("DUMP_DIR", "/data/dumps")
os.makedirs(DUMP_DIR, exist_ok=True)

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
bot = Bot(BOT_TOKEN)
dp = Dispatcher()

@dp.message(F.document)
async def on_doc(msg: Message):
    if msg.chat.id != CHAT_ID:
        return
    fn = f"{int(msg.date.timestamp())}_{msg.document.file_name}"
    path = os.path.join(DUMP_DIR, fn)
    await bot.download(msg.document, destination=path)
    logging.info("saved %s (%s bytes)", path, msg.document.file_size)

@dp.message(F.text.startswith("/status"))
async def status(msg: Message):
    if msg.chat.id != CHAT_ID:
        return
    files = os.listdir(DUMP_DIR)
    await msg.answer(f"dumps: {len(files)}")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())