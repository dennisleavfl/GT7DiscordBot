import discord
from discord.ext import commands
import config
from utils.leaderboard import build_embed


class Standings(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def tabelle(self, ctx):
        embed = build_embed()
        await ctx.send(embed=embed)


    @commands.command()
    async def update_table(self, ctx):
        channel = self.bot.get_channel(config.STANDINGS_CHANNEL_ID)

        if not channel:
            await ctx.send("❌ Channel nicht gefunden")
            return

        await channel.send(embed=build_embed())
        await ctx.send("🏆 Tabelle aktualisiert!")


async def setup(bot):
    await bot.add_cog(Standings(bot))
