import os
from aiogram import Router, types, F
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import FSInputFile
from keyboards import get_quiz_keyboard, get_restart_keyboard, get_social_share_keyboard, get_contact_keyboard
from quiz_data import questions, animals

router = Router()


# Состояния для викторины
class QuizState(StatesGroup):
    q_num = State()
    scores = State()


@router.message(CommandStart())
async def start_command(message: types.Message):
    # Отправляем приветственное фото
    welcome_image_path = "images/zoo_welcome.jpg"

    if os.path.exists(welcome_image_path):
        photo = FSInputFile(welcome_image_path)
        await message.answer_photo(
            photo=photo,
            caption="🐘 Привет! Я бот Московского зоопарка.\n\n"
                    "Давай узнаем, кто твоё тотемное животное!\n"
                    "Отправь /quiz, чтобы начать викторину."
        )
    else:
        await message.answer(
            "🐘 Привет! Я бот Московского зоопарка.\n\n"
            "Давай узнаем, кто твоё тотемное животное!\n"
            "Отправь /quiz, чтобы начать викторину."
        )


@router.message(Command("quiz"))
async def start_quiz(message: types.Message, state: FSMContext):
    await state.set_data({"q_num": 0, "scores": [0, 0, 0, 0]})
    await send_question(message, state, 0)


async def send_question(message: types.Message, state: FSMContext, q_index: int):
    if q_index >= len(questions):
        await finish_quiz(message, state)
        return

    q = questions[q_index]
    kb = get_quiz_keyboard(q["options"])
    await message.answer(f"❓ Вопрос {q_index + 1}/{len(questions)}: {q['text']}", reply_markup=kb)


@router.callback_query(F.data.startswith("ans_"))
async def handle_answer(callback: types.CallbackQuery, state: FSMContext):
    data = await state.get_data()
    scores = data["scores"]
    q_num = data["q_num"]

    parts = callback.data.split("_")[1:]
    scores = [scores[i] + int(parts[i]) for i in range(4)]

    q_num += 1
    await state.update_data({"scores": scores, "q_num": q_num})

    if q_num >= len(questions):
        await finish_quiz(callback.message, state)
    else:
        await send_question(callback.message, state, q_num)

    await callback.answer()


async def finish_quiz(message: types.Message, state: FSMContext):
    data = await state.get_data()
    scores = data["scores"]

    max_score = max(scores)
    animal_id = scores.index(max_score)
    animal = animals[animal_id]

    # Отправляем фото животного
    # Очищаем имя от эмодзи
    name_for_file = animal['name'].replace("🐘", "").replace("🦁", "").replace("🦊", "").replace("🦩", "").strip().lower()
    image_path = f"images/{name_for_file}.jpg"

    if os.path.exists(image_path):
        photo = FSInputFile(image_path)
        await message.answer_photo(
            photo=photo,
            caption=f"✨ Ваш тотем — **{animal['name']}**!",
            parse_mode="Markdown"
        )
    else:
        # Отправляем текст без фото
        await message.answer(f"✨ Ваш тотем — **{animal['name']}**!", parse_mode="Markdown")

    # Текстовое описание
    await message.answer(
        f"🔥 {animal['description']}\n\n"
        "✨ Хочешь помочь настоящему животному в Московском зоопарке?\n"
        "Программа «Возьми животное под опеку» позволяет заботиться о нём лично.",
        parse_mode="Markdown"
    )

    # Контактная информация
    await message.answer(
        f"📞 Хотите взять {animal['name']} под опеку?\n"
        f"Свяжитесь с нами: opeka@moscowzoo.ru или +74951234567\n\n"
        f"При обращении укажите ваш результат викторины: {animal['name']}",
        reply_markup=get_contact_keyboard()
    )

    # Кнопка перезапуска
    await message.answer("🔄 Хочешь пройти викторину ещё раз?", reply_markup=get_restart_keyboard())

    # Кнопка поделиться
    await message.answer("📱 Поделись результатом с друзьями!", reply_markup=get_social_share_keyboard(animal['name']))

    await state.clear()


@router.callback_query(F.data == "restart")
async def restart_quiz(callback: types.CallbackQuery, state: FSMContext):
    await start_quiz(callback.message, state)
    await callback.answer()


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


@router.message(Command("feedback"))
async def feedback_start(message: types.Message):
    await message.answer(
        "📝 Пожалуйста, напишите ваш отзыв или пожелание.\n"
        "Мы будем рады улучшить нашу викторину!"
    )


@router.message()
async def unknown_command(message: types.Message):
    await message.answer(
        "🤔 Я не понял эту команду.\n"
        "Доступные команды:\n"
        "/start — приветствие\n"
        "/quiz — начать викторину\n"
        "/help — помощь\n"
        "/feedback — оставить отзыв"
    )