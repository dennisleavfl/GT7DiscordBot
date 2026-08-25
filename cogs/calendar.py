from discord.ext import commands
import discord

class Calendar(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def race(self, ctx, name: str):
        embed = discord.Embed(title=f"🏁 Rennen: {name}")
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Calendar(bot))
