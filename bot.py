import os
import threading
import telebot
from flask import Flask

TOKEN = os.environ.get("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("BOT_TOKEN is missing!")

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "🔥 WELCOME TO HITLER BOY LIKE BOT 🔥\n\nBot is online!\nUse /help for commands.")

@bot.message_handler(commands=['help'])
def help_command(message):
    bot.reply_to(message, "📌 AVAILABLE COMMANDS\n\n/start - Start the bot\n/help - Show help")

@app.route("/")
def home():
    return "HITLER BOY BOT IS RUNNING!"

def run_bot():
    bot.infinity_polling()

if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
