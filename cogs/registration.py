from discord.ext import commands
import database

class Registration(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def registrieren(self, ctx, psn: str, klasse: str):
        database.register_driver(ctx.author.id, psn, klasse)
        await ctx.send(f"Registriert: {psn} | Klasse: {klasse}")

async def setup(bot):
    await bot.add_cog(Registration(bot))
