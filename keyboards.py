from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def get_quiz_keyboard(options):
    kb = []
    for i, opt in enumerate(options):
        text = opt[0]
        scores = "_".join(str(opt[idx]) for idx in range(1, 5))
        cb_data = f"ans_{scores}"
        kb.append([InlineKeyboardButton(text=text, callback_data=cb_data)])
    return InlineKeyboardMarkup(inline_keyboard=kb)

def get_restart_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔄 Пройти викторину снова", callback_data="restart")]
    ])

def get_social_share_keyboard(animal_name):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📱 Поделиться результатом", switch_inline_query=f"Моё тотемное животное — {animal_name} от Московского зоопарка! Узнай своё: @moscow_zoo_totemchik_bot")],
        [InlineKeyboardButton(text="🐘 На сайт зоопарка", url="https://moscowzoo.ru")]
    ])
def get_contact_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📧 Написать сотруднику", url="mailto:opeka@moscowzoo.ru")],
        [InlineKeyboardButton(text="📱 Позвонить", url="tel:+74951234567")]
    ])