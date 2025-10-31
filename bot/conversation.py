# bot/conversation.py
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from telegram.ext import ConversationHandler, CommandHandler, MessageHandler, filters
from database.database import add_user, get_user, add_task
from bot.channel_management import create_task_channel

# States
TASK_TYPE, SCHEDULE = range(2)

async def new_task(update, context):
    """Starts the conversation to create a new task."""
    telegram_id = update.message.from_user.id
    add_user(telegram_id)
    await update.message.reply_text(
        "Let's create a new task. What type of task do you want to create?\n"
        "You can choose 'writing' or 'ai_topic'."
    )
    return TASK_TYPE

async def task_type(update, context):
    """Stores the task type and asks for the schedule."""
    context.user_data['task_type'] = update.message.text
    await update.message.reply_text(
        "Great! Now, at what time do you want to schedule this task?\n"
        "Please use the format HH:MM (e.g., 09:00)."
    )
    return SCHEDULE

async def schedule(update, context):
    """Stores the schedule and ends the conversation."""
    context.user_data['schedule'] = update.message.text
    telegram_id = update.message.from_user.id
    user = get_user(telegram_id)
    if user:
        task_type = context.user_data['task_type']
        task_name = f"{task_type.capitalize()} Practice"
        channel_id = await create_task_channel(context.bot, telegram_id, task_name)
        add_task(user[0], task_type, context.user_data['schedule'], channel_id)
        await update.message.reply_text(
            f"Task of type '{task_type}' scheduled at {context.user_data['schedule']}. A new channel has been created for this task."
        )
    else:
        await update.message.reply_text("Could not find user. Please start the bot again.")

    return ConversationHandler.END

async def cancel(update, context):
    """Cancels and ends the conversation."""
    await update.message.reply_text('Task creation cancelled.')
    return ConversationHandler.END

def get_conversation_handler():
    """Returns the conversation handler."""
    conv_handler = ConversationHandler(
        entry_points=[CommandHandler('newtask', new_task)],
        states={
            TASK_TYPE: [MessageHandler(filters.TEXT & ~filters.COMMAND, task_type)],
            SCHEDULE: [MessageHandler(filters.TEXT & ~filters.COMMAND, schedule)],
        },
        fallbacks=[CommandHandler('cancel', cancel)],
    )
    return conv_handler
