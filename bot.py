import discord
from discord.ext import commands
import asyncio
import config
import database
import os

TOKEN = config.DISCORD_TOKEN
GUILD_ID = config.GUILD_ID


intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print("=================================")
    print(f"BOT ONLINE: {bot.user}")
    print("=================================")


async def load_extensions():
    print("Loading database...")
    database.setup()
    print("Database ready ✔")

    print("Loading cogs...")

    for file in os.listdir("./cogs"):
        if file.endswith(".py"):
            try:
                await bot.load_extension(f"cogs.{file[:-3]}")
                print(f"✔ LOADED: cogs.{file[:-3]}")
            except Exception as e:
                print(f"❌ ERROR: {file}")
                print(e)


async def main():
    async with bot:
        await load_extensions()
        await bot.start(TOKEN)


asyncio.run(main())

