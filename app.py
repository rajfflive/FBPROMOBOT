from flask import Flask, request
import os
import telegram
from telegram import Update

app = Flask(__name__)
BOT_TOKEN = os.getenv("BOT_TOKEN")

@app.route('/', methods=['GET'])
def home():
    return "Bot is running!"

# Webhook route (Vercel ke liye zaroori hai)
@app.route('/api/webhook', methods=['POST'])
def webhook():
    if request.method == "POST":
        # Yahan aap apna bot ka logic handle kar sakte hain
        return "OK", 200
    return "Method Not Allowed", 405

# Agar Vercel ko entrypoint chahiye toh ye zaroori hai
app = app
