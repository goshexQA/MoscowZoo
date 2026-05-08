import asyncio
import sys
import logging
import types

from aiogram import Bot, Dispatcher
from config import BOT_TOKEN
from handlers import router
from database import init_db

if sys.platform == 'win32':
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

logging.basicConfig(level=logging.INFO)

async def main():
    await init_db()
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    dp.include_router(router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
@router.message(Command("help"))
async def help_command(message: types.Message):
    await message.answer(
        "📚 *Справка по боту*\n\n"
        "*/start* — начать общение с ботом\n"
        "*/quiz* — начать викторину\n"
        "*/feedback* — оставить отзыв\n"
        "*/help* — эта справка\n\n"
        "💡 Викторина состоит из 5 вопросов.\n"
        "   Нажимайте на кнопки с вариантами ответов.\n"
        "   В конце вы узнаете своё тотемное животное!",
        parse_mode="Markdown"
    )