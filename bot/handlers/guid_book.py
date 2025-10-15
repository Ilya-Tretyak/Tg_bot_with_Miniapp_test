from aiogram import Router, types, F
from aiogram.exceptions import TelegramBadRequest
from aiogram.types import InlineKeyboardButton,InlineKeyboardMarkup

from bot.keyboard.inline import back


router = Router()


@router.callback_query(F.data=="guid_book")
async def guid_book(callback: types.CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(
        text="Здесь будет присылаться ваш Guidbook для клиентов!",
        reply_markup=back()
    )
