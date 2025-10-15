from aiogram.types import InlineKeyboardButton,InlineKeyboardMarkup, WebAppInfo

def accept_data():
    return InlineKeyboardMarkup(
                inline_keyboard=[
                    [InlineKeyboardButton(
                        text="Согласен на обработку данных",
                        callback_data="accept_data"
                    )]
                ]
            )

def admin_main():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(
                text="⌨️ Админка",
                web_app=WebAppInfo(url="https://l4mtza-212-46-10-44.ru.tuna.am/admin")
            )],
            [InlineKeyboardButton(
                text="📢 Сделать рассылку",
                callback_data="new_post"
            )],
            [InlineKeyboardButton(
                text="🔥 Опубликовать новую акцию",
                callback_data="new_promo"
            )]
        ]
    )

def main():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(
                text="🎁 Получить гайдбук",
                callback_data="guid_book"
            )],
            [InlineKeyboardButton(
                text="🛍 Каталог товаров",
                web_app=WebAppInfo(url="https://l4mtza-212-46-10-44.ru.tuna.am")
            )],
            [InlineKeyboardButton(
                text="🔥 Акции",
                callback_data="promo"
            )],
            [InlineKeyboardButton(
                text="👩‍💼 Консультант",
                callback_data="consultation"
            )]
        ]
    )

def back():
    return InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text="← Назад", callback_data="back"),]
            ]
        )

def consultation_kb():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="💬 Задать вопрос консультанту", callback_data="new_consultation")],
            [InlineKeyboardButton(text="← Назад", callback_data="back")]
        ]
    )

def post_cancel():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="← Отмена", callback_data="cancel")],
        ]
    )

def post_confirm():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="✅ Подтвердить", callback_data="confirm")],
            [InlineKeyboardButton(text="❌ Отменить", callback_data="cancel ")]
        ])
