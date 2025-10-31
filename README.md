# Daily Task Bot

A Telegram bot that provides daily writing practice and AI topic notifications.

## Features

- **Daily Writing Practice:** Receive daily writing prompts at a user-defined time.
- **AI Topic Notifications:** Get updates on interesting AI-related topics.
- **Task Configuration:** Easily set up and manage tasks through a simple conversation with the bot.
- **Task-Specific Channels:** Each task is assigned its own dedicated channel to keep everything organized.

## Deployment

To deploy this bot, you will need to have Docker installed on your Linux server.

### 1. Configuration

Create a `.env` file in the project's root directory and add your Telegram bot token and OpenAI API key to it.

```
TELEGRAM_BOT_TOKEN="YOUR_TELEGRAM_BOT_TOKEN"
OPENAI_API_KEY="YOUR_OPENAI_API_KEY"
```

### 2. Build the Docker Image

Open a terminal in the project's root directory and execute the following command to build the Docker image:

```bash
docker build -t daily-task-bot .
```

### 3. Run the Docker Container

Once the image has been successfully built, you can run it as a container using the following command:

```bash
docker run -d --env-file .env --name daily-task-bot-container daily-task-bot
```

The bot will now be running in the background. To view the logs, you can use the following command:

```bash
docker logs -f daily-task-bot-container
```
