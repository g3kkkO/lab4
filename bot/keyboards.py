from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
)


CURRENCIES = {
    "USD": "Доллар США",
    "EUR": "Евро",
    "CNY": "Китайский юань",
    "GBP": "Британский фунт",
    "JPY": "Японская иена",
}


def main_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="Выбор валюты"),
                KeyboardButton(text="Получить валюту"),
            ]
        ],
        resize_keyboard=True,
    )


def currency_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=f"{code} — {name}", callback_data=f"currency:{code}")]
            for code, name in CURRENCIES.items()
        ],
    )
