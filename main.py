import os
import discord
from discord.ext import commands
from flask import Flask
from threading import Thread

app = Flask(__name__)

@app.route("/")
def home():
    return "Doraemon Bot Online"

def run_web():
    app.run(host="0.0.0.0", port=8080)

Thread(target=run_web).start()


TOKEN = os.getenv("TOKEN")

intents = discord.Intents.all()

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)

@bot.event
async def on_ready():
    print("BOT ONLINE:", bot.user)

bot.run(TOKEN)
