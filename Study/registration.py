from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup, FSInputFile
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
import json
import random
from pathlib import Path

router = Router()

# ----------------------------
# Стейт для теста
# ----------------------------
class QuizState(StatesGroup):
    taking_test = State()

# ----------------------------
# Функция показа стартового меню
# ----------------------------
async def show_start_menu(message: Message):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Быстрый тест", callback_data="quick_test")]
        ]
    )
    photo_path = Path("images/welcome.png")  # путь к картинке
    if photo_path.exists():
        photo = FSInputFile(path=str(photo_path))
        await message.answer_photo(
            photo=photo,
            caption="Добро пожаловать! Нажмите кнопку ниже, чтобы начать:",
            reply_markup=keyboard
        )
    else:
        # Если картинка не найдена
        await message.answer(
            "Добро пожаловать! Нажмите кнопку ниже, чтобы начать:",
            reply_markup=keyboard
        )

# ----------------------------
# Старт бота
# ----------------------------
@router.message(Command("start"))
async def start_bot(message: Message):
    await show_start_menu(message)

# ----------------------------
# Функция показа вопроса
# ----------------------------
async def send_question(callback: CallbackQuery, state: FSMContext, question_index=0):
    data = await state.get_data()
    questions = data.get("questions")

    # Если вопросы ещё не загружены
    if questions is None:
        file_path = Path("tests/bartenders/level1.json")
        if not file_path.exists():
            await callback.message.answer("Файл с тестами не найден!")
            return
        with open(file_path, "r", encoding="utf-8") as f:
            questions = json.load(f)
        random.shuffle(questions)
        await state.update_data(questions=questions)

    if question_index >= len(questions):
        # Тест закончен
        await state.clear()
        await callback.message.answer("Тест завершён! Возвращаемся в меню.")
        await show_start_menu(callback.message)
        return

    q = questions[question_index]
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=opt, callback_data=f"answer_{question_index}_{i}")]
            for i, opt in enumerate(q["options"])
        ]
    )
    await callback.message.answer(q["question"], reply_markup=keyboard)

# ----------------------------
# Кнопка «Быстрый тест»
# ----------------------------
@router.callback_query(lambda c: c.data == "quick_test")
async def quick_test_callback(callback: CallbackQuery, state: FSMContext):
    await state.set_state(QuizState.taking_test)
    await send_question(callback, state, question_index=0)
    await callback.answer()

# ----------------------------
# Обработка ответа
# ----------------------------
@router.callback_query(lambda c: c.data.startswith("answer_"))
async def answer_callback(callback: CallbackQuery, state: FSMContext):
    parts = callback.data.split("_")
    if len(parts) != 3:
        await callback.answer("Ошибка данных", show_alert=True)
        return

    _, question_index, option_index = parts
    try:
        question_index = int(question_index)
        option_index = int(option_index)
    except ValueError:
        await callback.answer("Ошибка данных", show_alert=True)
        return

    data = await state.get_data()
    questions = data.get("questions")
    if not questions:
        await callback.answer("Вопросы не найдены. Попробуйте снова.", show_alert=True)
        return

    if question_index >= len(questions):
        await callback.answer("Вопрос не найден.", show_alert=True)
        return

    question = questions[question_index]
    selected_option = question["options"][option_index]

    if selected_option == question["answer"]:
        await callback.message.answer("✅ Правильно!")
    else:
        await callback.message.answer(f"❌ Неправильно! Правильный ответ: {question['answer']}")

    # Переходим к следующему вопросу
    await send_question(callback, state, question_index + 1)
    await callback.answer()