import asyncio
import aiohttp
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command

# --- TOKEN ---
API_TOKEN = '8253259918:AAHfRmQgd-12OV6ZqYCZGA1gAodjmz7ytLE'
bot = Bot(token=API_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(m: types.Message):
    await m.answer(f"Salom {m.from_user.first_name}! 🚀\nBot serverda muvaffaqiyatli ishga tushdi!")

@dp.message(Command("kurs"))
async def kurs(m: types.Message):
    async with aiohttp.ClientSession() as session:
        async with session.get("https://cbu.uz/uz/arkhiv-kursov-valyut/json/") as resp:
            data = await resp.json()
            usd = next(x for x in data if x["Ccy"] == "USD")
            await m.answer(f"🇺🇸 1 USD = {usd['Rate']} so'm")

async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
