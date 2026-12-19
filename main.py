# 9130229374:AAHDMIh9lSBEzAH2r6_tSRyzLtgOm-LyNSg
# ====================================
#             IMPORTS
# ====================================
# import library and functions for chat bot
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.types import Message,CallbackQuery
from aiogram.filters import Command
from aiogram import F
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.memory import MemoryStorage
from keyb import create_menu,keyb,create_question
from translations import texts
from db import create_table, save_application
import logging
import asyncio
import re
logging.basicConfig(level=logging.INFO)
logging.info("Bot started")

bot = Bot(
    token = '9130229374:AAHDMIh9lSBEzAH2r6_tSRyzLtgOm-LyNSg', #token = 'Your_token_father'
    default = DefaultBotProperties(parse_mode = ParseMode.HTML)
)
dp = Dispatcher(storage=MemoryStorage())
user_language = {}
# ====================================
#          MESSAGE HANDLERS
# ====================================
# Handle the /start command
@dp.message(Command("start"))
async def echo(message: Message):
    user_language[message.from_user.id] = "ru"
    await message.answer("Enter the language you want to communicate in:", reply_markup=keyb)
# Handle the /question command
@dp.message(Command("question"))
async def start(message: Message):
    language = user_language.get(message.from_user.id, "ru")
    await message.answer(
        texts[language]["question"],
        reply_markup=create_question(language)
    )
    print("User ID:", message.from_user.id)
    print("user language:", language)
    print("text:",texts[language]["question"])

@dp.callback_query(F.data == "add_channel")
async def add_channel(callback: CallbackQuery):
    await callback.answer()
    language = user_language.get(callback.from_user.id, "ru")
    await callback.message.answer(
        texts[language]["add_channel"]
    )
@dp.callback_query(F.data == "no_channel")
async def no_channel(callback: CallbackQuery):
    await callback.answer()
    language = user_language.get(callback.from_user.id, "ru")
    await callback.message.answer(
        texts[language]["no_channel"]
    )
# ====================================
#             DATABASE
# ====================================
# Save user application data to the database
class qualification(StatesGroup):
    email = State()
    level = State()
    projects = State()
@dp.message(F.text.in_([
    "Пройти квалификацию",
    "Take the qualification test"
]))
async def start_qualification(message: Message, state: FSMContext):
    language = user_language.get(message.from_user.id, "ru")
    await message.answer(
        texts[language]["registration"]["start"]
    )
    await state.set_state(qualification.email)

@dp.message(qualification.email)
async def process_email(message: Message, state: FSMContext):
    language = user_language.get(message.from_user.id, "ru")
    email = message.text.strip()
    pattern = r'\b[a-zA-Z0-9._]+@[a-zA-Z0-9]+\.[a-zA-Z]+\b'
    if not re.fullmatch(pattern, email):
            await message.answer(texts[language]["registration"]["email_format"])
            return
    await state.update_data(email=message.text)
# save email to database
    await message.answer(
        texts[language]["registration"]["level"]
    )
    await state.set_state(qualification.level)

@dp.message(qualification.level)
async def process_level(message: Message, state: FSMContext):
    language = user_language.get(message.from_user.id, "ru")
    await state.update_data(level=message.text)
    await message.answer(
        texts[language]["registration"]["projects"]
    )
    await state.set_state(qualification.projects)
# save level to database
@dp.message(qualification.projects)
async def process_projects(message: Message, state: FSMContext):    
    language = user_language.get(message.from_user.id, "ru")
    await state.update_data(projects=message.text)
    data = await state.get_data()
    save_application(
        telegram_id=message.from_user.id,
        email=data["email"],
        level=data["level"],
        projects=int(data["projects"])
    )
# save everything to database
    print(data)
    await message.answer(
        texts[language]["registration"]["end"], reply_markup=create_menu(language)
    )
    await state.clear()
# ====================================
#             KEYBOARDS
# ====================================
# Handle language selection buttons
@dp.message(F.text == "🇷🇺RU")
async def russian(message: Message):
    user_language[message.from_user.id] = "ru"
    await message.answer(
        texts["ru"]["welcome"], reply_markup=create_menu("ru")
    )
@dp.message(F.text == "🇺🇸EN")
async def english(message: Message):
    user_language[message.from_user.id] = "en"
    await message.answer(
        texts["en"]["welcome"], reply_markup=create_menu("en")
    )
# Handle menu buttons
@dp.message(F.text.in_([
    "📥 Гайд по установке",
    "📥 Install Guide"
]))
async def show_guides(message: Message):
    language = user_language.get(message.from_user.id, "ru")
    await message.answer( 
        texts[language]["install_guide"]
    )
@dp.message(F.text.in_([
    "📖 Мануалы",
    "📖 Manuals"
]))
async def show_manuals(message: Message):
    language = user_language.get(message.from_user.id, "ru")
    await message.answer(
        texts[language]["manuals"]
    )
@dp.message(F.text.in_([
    "📽️ ВидеоГайды",
    "📽️ Videos"
]))
async def show_videos(message: Message):
    language = user_language.get(message.from_user.id, "ru")
    await message.answer(
        texts[language]["videos"]
    )

async def main():
    create_table()
    await dp.start_polling(bot)

if __name__=="__main__":
    asyncio.run(main())
