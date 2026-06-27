import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.filters import CommandStart

# Сюда нужно вставить токен бота от @BotFather
BOT_TOKEN = "8880081750:AAHcVGpyOLTZfo563RyRq8Di1cA29bMbES8"
# Сюда вставь свой числовой ID из Telegram, чтобы получать заявки
ADMIN_ID = 5520647265  

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Главное меню с кнопками под сообщением (Inline)
def get_main_menu():
    buttons = [
        [InlineKeyboardButton(text="💰 Цены и услуги", callback_data="services")],
        [InlineKeyboardButton(text="📞 Контакты", callback_data="contacts")],
        [InlineKeyboardButton(text="✍️ Оставить заявку", callback_data="order")]
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)

# Хэндлер на команду /start
@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        f"Привет, {message.from_user.first_name}! Я бот-помощник. Чем могу помочь?",
        reply_markup=get_main_menu()
    )

# Обработка нажатий на кнопки
@dp.callback_query(F.data == "services")
async def show_services(callback):
    await callback.message.edit_text(
        "📋 Наши услуги:\n1. Настройка рекламы — 500р\n2. Дизайн логотипа — 1000р",
        reply_markup=get_main_menu()
    )

@dp.callback_query(F.data == "contacts")
async def show_contacts(callback):
    await callback.message.edit_text(
        "📍 Наш офис: ул. Пушкина, дом 10\n📱 Телефон: +7 (999) 000-00-00\nПисать: @manager_username",
        reply_markup=get_main_menu()
    )

@dp.callback_query(F.data == "order")
async def make_order(callback):
    await callback.message.answer("Пожалуйста, напишите вашу задачу ОДНИМ сообщением. Менеджер сразу её получит!")
    await callback.answer()

# Пересылка любого текстового сообщения (заявки) админу
# Пересылка любого текстового сообщения (заявки) админу
@dp.message(F.text)
async def forward_order(message: Message):
    # Если пишет сам админ, бот просто отвечает ему, а не пересылает сообщение сам себе
    if message.from_user.id == ADMIN_ID:
        await message.answer("Вы администратор. Чтобы протестировать отправку заявок, напишите боту с другого аккаунта Telegram.")
        return

    text_for_admin = (
        f"🔔 **Новая заявка!**\n"       
        f"👤 От: {message.from_user.full_name} (@{message.from_user.username})\n"
        f"📝 Текст: {message.text}"
    )
    
    try:
        # Пытаемся отправить сообщение админу
        await bot.send_message(chat_id=ADMIN_ID, text=text_for_admin)
        await message.answer("✅ Ваша заявка успешно отправлена! С вами свяжутся.")
    except Exception as e:
        # Если админ не запустил бота, выведется понятная ошибка
        print(f"❌ Ошибка отправки админу: {e}")
        print("⚠️ СКОРЕЕ ВСЕГО: Вы забыли запустить бота со своего личного аккаунта! Нажмите /start в боте.")
        await message.answer("❌ Произошла ошибка при отправке заявки. Попробуйте позже.")


async def main():
    print("Бот успешно запущен и готов к работе!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
