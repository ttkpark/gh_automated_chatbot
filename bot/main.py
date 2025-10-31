# bot/main.py

import logging
import sys
import os

# Add the project root to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from telegram.ext import Application, CommandHandler, MessageHandler, filters
from config import TELEGRAM_BOT_TOKEN
from database.database import initialize_database
from bot.conversation import get_conversation_handler
from bot.scheduler import run_scheduler
from bot.evaluation import evaluate_writing

# Enable logging
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                    level=logging.INFO)

logger = logging.getLogger(__name__)

# Define a few command handlers. These usually take the two arguments update and
# context. Error handlers also receive the raised TelegramError object in error.
async def start(update, context):
    """Send a message when the command /start is issued."""
    await update.message.reply_text('Hi!')

async def help_command(update, context):
    """Send a message when the command /help is issued."""
    await update.message.reply_text('Help!')

async def handle_message(update, context):
    """Handle user messages, evaluating them as writing practice."""
    evaluation = await evaluate_writing(update.message.text)
    await update.message.reply_text(evaluation)

def main():
    """Start the bot."""
    # Initialize the database
    initialize_database()

    # Create the Application and pass it your bot's token.
    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

    # Add conversation handler
    conv_handler = get_conversation_handler()
    application.add_handler(conv_handler)

    # on different commands - answer in Telegram
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))

    # on noncommand i.e message - echo the message on Telegram
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # Run the scheduler in a separate thread
    run_scheduler(application.bot)

    # Run the bot until the user presses Ctrl-C
    application.run_polling()

if __name__ == '__main__':
    main()
