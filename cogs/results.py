import discord
from discord.ext import commands
import database
from utils.sheets import fetch_results
from utils.leaderboard import build_embed
import config


POINTS = [25, 18, 15, 12, 10, 8, 6, 4, 2, 1]


class Results(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def import_results(self, ctx, url: str):

        try:
            data = fetch_results(url)
        except Exception as e:
            await ctx.send(f"❌ Fehler beim Laden der Daten: {e}")
            return

        imported = 0

        for row in data[1:]:
            try:
                name = row[0].strip()
                position = int(row[1])

                points = POINTS[position - 1] if position <= len(POINTS) else 0

                conn = database.connect()
                c = conn.cursor()

                c.execute("SELECT user_id FROM drivers WHERE name=?", (name,))
                result = c.fetchone()

                conn.close()

                if result:
                    database.add_points(result[0], points)
                    imported += 1

            except:
                continue

        await ctx.send(f"🏁 Ergebnisse importiert! ({imported} Fahrer aktualisiert)")

        # =========================
        # LIVE TABELLEN UPDATE
        # =========================
        channel = ctx.guild.get_channel(config.STANDINGS_CHANNEL_ID)

        if channel:
            await channel.send(embed=build_embed())


async def setup(bot):
    await bot.add_cog(Results(bot))
