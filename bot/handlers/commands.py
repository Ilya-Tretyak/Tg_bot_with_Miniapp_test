from aiogram import Router, types, F
from aiogram.exceptions import TelegramBadRequest
from aiogram.filters import Command

from webapp.database import add_user, get_user

from bot.keyboard.inline import accept_data, admin_main, main


router = Router()


@router.message(Command("start"))
async def start_handler(message: types.Message):
    user = get_user(message.from_user.id)

    if not user:
        await message.answer(
            text="⚠️ <b>Привет!</b>\n Перед использованием бота, пожалуйста, <b>согласись на обработку твоих данных</b>.",
            reply_markup=accept_data(),
            parse_mode="html"
        )
    else:
        await send_main_menu(message)


@router.callback_query(F.data=="accept_data")
async def accept_data_handler(callback: types.CallbackQuery):
    user = callback.from_user
    # Добавляем пользователя в БД
    add_user(
        telegram_id=user.id,
        username=user.username,
        first_name=user.first_name,
        last_name=user.last_name
    )
    await callback.answer("Спасибо, ты добавлен в базу!")
    await send_main_menu(callback.message)


async def send_main_menu(message: types.Message):
    if message.text[:2] == "⚠️":
        await message.delete()
    await message.answer(
        text="Добро пожаловать в наш магазин!",
        reply_markup=main()
    )


@router.callback_query(F.data=="back")
async def back_handler(callback: types.CallbackQuery):
    user = get_user(callback.from_user.id)
    await callback.answer()
    await callback.message.edit_text(
        text="≣ Главное меню",
        reply_markup=main()
    )


@router.message(Command("admin"))
async def admin_handler(message: types.Message):
    user = get_user(message.from_user.id)
    try:
        await message.delete()
    except TelegramBadRequest:
        pass

    if user["is_admin"]:
        await message.answer(
            text="Добро пожаловать в наш магазин!",
            reply_markup=admin_main()
        )
    else:
        await message.answer(
            text="У вас нет прав администратора!",
            reply_markup=main()
        )
