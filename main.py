# #AIOGRAM
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
import asyncio
import re

#AI
from ai_search import final_query_handler

def clean_text(text: str) -> str:
    text = re.sub(r'http\S+|www\S+|@\w+', '', text)
    text = re.sub(r'[^\w\s.,!?а-яА-ЯёЁ]', '', text)
    text = text.strip() 
    return text

TOKEN = '8073950095:AAE1c__aEiLH9Nq89cD4y1iGnyGXdnkWcD4'

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("Здравствуйте! \n\nЯ - бот помощник гимназии. \n\nЯ отвечаю на основные вопросы связанные с обучением в Гимназии 1 им.А.С.Пушкина. \n\nНапишите вопрос и я попробую ответить на него используя информационную базу. Если не получится, переведу вас на администратора. \n\nПриятного общения! 👍👍👍")
    
@dp.message(F.text)
async def message_handler(message: types.Message):
    user_message = message.text
    quety = clean_text(user_message)
    await message.answer(final_query_handler(quety))
    
    
# Запуск бота
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
