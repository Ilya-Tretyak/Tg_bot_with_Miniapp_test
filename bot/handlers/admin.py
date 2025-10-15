from aiogram import types, Router, F
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

from bot.keyboard.inline import post_cancel, post_confirm, admin_main
from webapp.database import get_all_users


router = Router()


class BroadcastState(StatesGroup):
    waiting_for_message = State()
    confirmation = State()


@router.callback_query(F.data=="new_post")
async def new_post_callback(callback: types.CallbackQuery, state: FSMContext):
    await callback.answer()
    await callback.message.edit_text(
        text="✉️ Отправьте сообщение для рассылки (текст, фото, видео или документ):",
        reply_markup=post_cancel()
    )
    await state.set_state(BroadcastState.waiting_for_message)


@router.message(BroadcastState.waiting_for_message)
async def process_broadcast_message(message: types.Message, state: FSMContext):
    await state.update_data(message=message)
    await message.answer(
        f"Подтвердите рассылку для пользователей:\n\n"
        f"Содержание:\n{message.text if message.text else 'Медиа-сообщение'}",
        reply_markup=post_confirm()
    )
    await state.set_state(BroadcastState.confirmation)


@router.callback_query(F.data == "confirm", BroadcastState.confirmation)
async def confirm_broadcast(callback: types.CallbackQuery, state: FSMContext):
    data = await state.get_data()
    message = data['message']
    users = get_all_users()

    for user in users:
        try:
            await message.send_copy(chat_id=user)
        except Exception as e:
            print(f"Ошибка отправки пользователю {user}: {e}")

    await callback.message.edit_text(
        text=f"✅ Рассылка завершена!\n\n"
        f"Всего пользователей: {len(users)}\n",
        reply_markup=admin_main()
    )
    await state.clear()
    await callback.answer()


@router.callback_query(F.data=="cancel")
async def cancel_callback(callback: types.CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(
        text="Рассылка отменена",
        reply_markup=admin_main()
    )
