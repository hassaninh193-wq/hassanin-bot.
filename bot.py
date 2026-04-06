import os
from flask import Flask
from threading import Thread
import telebot

app = Flask('')

@app.route('/')
def home():
    return "Bot is Running!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

TOKEN = "7226114799:AAFTPTqWplpTkKk2Nn665vWEwO19zjtaExM"
SOURCE_ID = -1002787564710
DESTINATION_ID = -1003896171384

bot = telebot.TeleBot(TOKEN)

@bot.channel_post_handler(func=lambda m: m.chat.id == SOURCE_ID)
def forward_msg(message):
    try:
        bot.copy_message(DESTINATION_ID, message.chat.id, message.message_id)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    keep_alive()
    bot.infinity_polling()
