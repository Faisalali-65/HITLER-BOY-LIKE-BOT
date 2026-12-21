import os
import telebot
from flask import Flask

TOKEN = os.environ.get("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("BOT_TOKEN is missing!")

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "🔥 WELCOME TO HITLER BOY LIKE BOT 🔥\n\n"
        "Bot is online!\n"
        "Use /help for commands."
    )

@bot.message_handler(commands=['help'])
def help_command(message):
    bot.reply_to(
        message,
        "📌 AVAILABLE COMMANDS\n\n"
        "/start - Start the bot\n"
        "/help - Show help"
    )

@app.route("/")
def home():
    return "Telegram Bot is running!"

if __name__ == "__main__":
    bot.infinity_polling()
