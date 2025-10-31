# bot/scheduler.py
import random
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from database.database import get_tasks_with_users
from bot.ai_topics import get_ai_topic
from bot.prompts import WRITING_PROMPTS

async def send_writing_prompt(bot, channel_id):
    """Sends a random writing prompt to the specified channel."""
    prompt = random.choice(WRITING_PROMPTS)
    print(f"Sending prompt to channel {channel_id}: {prompt}")
    await bot.send_message(chat_id=channel_id, text=prompt)

async def send_ai_topic(bot, channel_id):
    """Fetches an AI topic and sends it to the specified channel."""
    topic = await get_ai_topic()
    print(f"Sending AI topic to channel {channel_id}: {topic}")
    await bot.send_message(chat_id=channel_id, text=topic)

def schedule_tasks(bot, scheduler):
    """Fetches tasks from the database and schedules them."""
    tasks = get_tasks_with_users()
    for task in tasks:
        user_id, task_type, task_schedule, channel_id = task
        hour, minute = map(int, task_schedule.split(':'))

        if task_type == 'writing':
            scheduler.add_job(send_writing_prompt, 'cron', hour=hour, minute=minute, args=[bot, channel_id])
        elif task_type == 'ai_topic':
            scheduler.add_job(send_ai_topic, 'cron', hour=hour, minute=minute, args=[bot, channel_id])

def run_scheduler(bot):
    """Initializes and runs the scheduler."""
    scheduler = AsyncIOScheduler()
    schedule_tasks(bot, scheduler)
    scheduler.start()
    print("Scheduler started.")
