import os
import threading
import telebot
from flask import Flask

TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is Alive!"

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Bot chal gaya be! 🔥")

def run_flask():
    app.run(host="0.0.0.0", port=10000)

if __name__ == "__main__":
    threading.Thread(target=run_flask).start()
    print("Bot polling started...")
    bot.infinity_polling()
