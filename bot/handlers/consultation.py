from aiogram import Router, types, F, Bot
from aiogram.exceptions import TelegramBadRequest
from aiogram.fsm.context import FSMContext
from aiogram.types import InlineKeyboardButton,InlineKeyboardMarkup
from aiogram.fsm.state import State, StatesGroup

from bot.keyboard.inline import consultation_kb, back
from webapp.database import get_user
from bot.config import BOT_TOKEN, GROUP_ID


router = Router()
bot = Bot(BOT_TOKEN)

class Consultation(StatesGroup):
    new_consultation = State()

@router.callback_query(F.data=="consultation")
async def consultation(callback: types.CallbackQuery, state: FSMContext):
    await callback.answer()
    await state.set_state(Consultation.new_consultation)
    await callback.message.edit_text(
        text="💬Хотите обратиться с вопросом к нашем консультантам?",
        reply_markup=consultation_kb()
    )

@router.callback_query(F.data=="new_consultation")
async def consultation(callback: types.CallbackQuery, state: FSMContext):
    await callback.answer()
    await state.set_state(Consultation.new_consultation)
    await callback.message.edit_text(
        text="💬Напишите свой вопрос ниже <b>↓</b>.",
        parse_mode="html",
    )

@router.message(Consultation.new_consultation)
async def new_consultation(message: types.Message, state: FSMContext):
    user_info = (f"Пользователь: {message.from_user.full_name} (@{message.from_user.username})\n"
                 f"ID: {message.from_user.id}\n\n")
    question_text = f"Вопрос:\n{message.text}"

    await bot.send_message(
        chat_id=GROUP_ID,
        text=user_info + question_text,
    )
    await state.clear()

    try:
        await bot.delete_message(message.chat.id, message.message_id - 1)
        await message.delete()
    except TelegramBadRequest:
        pass

    await message.answer(
        text="✅ Ваш вопрос отправлен консультанту!\n"
             "Ближайшее время мы вам ответим 🙏",
        reply_markup=back()
    )

