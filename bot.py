import asyncio
import logging
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import Command, CommandStart
from aiogram.types import BotCommand, Message
from dotenv import load_dotenv

from cbr_api import get_all_rates, get_rate

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

logging.basicConfig(level=logging.INFO)


@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        "Привет! Я показываю курс валют ЦБ РФ.\n\n"
        "Команды:\n"
        "/rate USD — курс конкретной валюты\n"
        "/rates — курсы основных валют"
    )


@dp.message(Command("rate"))
async def cmd_rate(message: Message):
    parts = message.text.split()
    if len(parts) != 2:
        await message.answer("Формат: /rate USD")
        return

    code = parts[1].upper()
    rate = get_rate(code)

    if rate is None:
        await message.answer(f"Валюта {code} не найдена")
        return

    await message.answer(f"{code}: {rate:.2f}₽")


@dp.message(Command("rates"))
async def cmd_rates(message: Message):
    rates = get_all_rates(["USD", "EUR", "CNY", "GBP"])
    text = "\n".join(f"{code}: {value:.2f}₽" for code, value in rates.items())
    await message.answer(text)


@dp.message()
async def fallback(message: Message):
    await message.answer(
        "Не понял запрос. Используй:\n"
        "/rate USD — курс конкретной валюты\n"
        "/rates — курсы основных валют"
    )


async def main():
    await bot.set_my_commands([
        BotCommand(command="start", description="Начать"),
        BotCommand(command="rate", description="Курс конкретной валюты, напр. /rate USD"),
        BotCommand(command="rates", description="Курсы основных валют"),
    ])
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
