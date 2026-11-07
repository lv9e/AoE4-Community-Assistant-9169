import os
import discord
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

if not TOKEN:
    raise RuntimeError("Missing Discord Bot Token")

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)


@client.event
async def on_ready():
    print(f"Bot is online: {client.user}")
    print("Monitoring system initialized.")
    print("No messages or actions will be sent automatically.")


client.run(TOKEN)
