
from typing import Final
import os
from dotenv import load_dotenv
from telegram import Update 
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters

load_dotenv()

TOKEN: Final = os.getenv("TOKEN")
BOT_USERNAME: Final = os.getenv("BOT_USERNAME")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hello! I am your friendly bot. How can I assist you today?")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("I can help you with various tasks. Just let me know what you need!")

async def custom_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("This is a custom command response. You can customize this message as needed.")


# Responses

def handle_message(text: str) -> str:
    Processed_text = text.lower()

    if "hello" in Processed_text:
        return "Hello! How can I help you today?"
    elif "How are you doing?" in Processed_text:
        return "I'm doing well, thank you for asking! How can I assist you today?"
    else:
        return "I'm not sure how to respond to that. Please try asking something else or use the /help command."


async def handle_message_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message_type: str = update.message.chat.type
    text: str = update.message.text

    print(f"User ({update.message.from_user.first_name}) in {message_type}: {text}")

    if message_type == "group":
        if BOT_USERNAME in text:
            new_text: str = text.replace(BOT_USERNAME, "").strip()
            response: str = handle_message(new_text)
        else:
            return
    else:
        response: str = handle_message(text)

    # Send the response back to the user
    print(f"Bot response: {response}")
    await update.message.reply_text(response)

# Log errors
async def log_error(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print(f'Update {update} caused error {context.error}')


#start the Bot
if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()

    # Register Command Handlers 
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("custom", custom_command))

    # Register Message Handler for text messages
    app.add_handler(MessageHandler(filters.TEXT, handle_message_command))

    # Register error handler
    app.add_error_handler(log_error)

    print("Bot is running...")
    app.run_polling(poll_interval=3)