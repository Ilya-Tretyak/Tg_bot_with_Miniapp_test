from aiogram import Router, types, F
from aiogram.exceptions import TelegramBadRequest
from aiogram.types import InlineKeyboardButton,InlineKeyboardMarkup

from bot.keyboard.inline import back


router = Router()

@router.callback_query(F.data=="promo")
async def promo_handler(callback: types.CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(
        text="Здесь будут отображаться активные акции",
        reply_markup=back()
    )
