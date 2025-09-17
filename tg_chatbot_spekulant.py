import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters

# Настраиваем логирование
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.DEBUG)
logger = logging.getLogger(__name__)

# Ваш токен бота (убедитесь, что это верный токен!)
TOKEN = '8250598799:AAEcfjLzTe1WP48rvP5G-oY_qc1VWtKBKv8'

# Функция для обработки команды /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет! Я буду удалять системные сообщения в группе.")

# Проверка, является ли сообщение системным
def is_system_message(message):
    return any([
        message.new_chat_members,
        message.left_chat_member,
        message.group_chat_created,
        message.migrate_from_chat_id,
        message.migrate_to_chat_id,
        message.pinned_message,
        message.new_chat_title,
        message.new_chat_photo,
        message.delete_chat_photo
    ])

# Обработка сообщений для удаления системных уведомлений
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if is_system_message(update.message):
        logger.info(f"Удаляю системное сообщение ID={update.message.message_id}")
        await context.bot.delete_message(
            chat_id=update.message.chat_id,
            message_id=update.message.message_id
        )

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()

    # Добавляем обработчик команды /start
    app.add_handler(CommandHandler("start", start))

    # Все сообщения передаются единственному обработчику
    app.add_handler(MessageHandler(filters.ALL, handle_message))

    # Запускаем polling (получение сообщений)
    app.run_polling(timeout=30)