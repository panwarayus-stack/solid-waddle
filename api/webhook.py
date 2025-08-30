import os
from flask import Flask, request
import telebot

# ✅ Your bot token
BOT_TOKEN = "8492782828:AAHbPAvruc-j9_FLiksOM3QUBFuPVLH-waA"
bot = telebot.TeleBot(BOT_TOKEN)

app = Flask(__name__)

# /start command
@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message, "👋 Hey! Webhook is working fine!")

# /me command → show user info
@bot.message_handler(commands=["me"])
def me(message):
    user = message.from_user
    profile_link = f"https://t.me/{user.username}" if user.username else f"tg://user?id={user.id}"
    text = (
        f"🆔 ID: {user.id}\n"
        f"👤 Name: {user.first_name} {user.last_name or ''}\n"
        f"🔗 Profile: {profile_link}"
    )
    bot.send_message(message.chat.id, text)

# webhook endpoint
@app.route("/webhook", methods=["POST"])
def webhook():
    json_str = request.get_data().decode("UTF-8")
    update = telebot.types.Update.de_json(json_str)
    bot.process_new_updates([update])
    return "OK", 200

# just a test page
@app.route("/", methods=["GET"])
def home():
    return "✅ Bot is alive (via webhook)"
