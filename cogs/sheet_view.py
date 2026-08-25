import discord
from discord.ext import commands
from utils.sheets import fetch_results


class SheetView(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def sheet(self, ctx, url: str):
        """Saubere Meisterschaftstabelle"""

        try:
            data = fetch_results(url)
        except Exception as e:
            await ctx.send(f"❌ Fehler: {e}")
            return

        if len(data) < 2:
            await ctx.send("❌ Keine Daten gefunden")
            return

        rows = data[1:]

        medals = {1: "🥇", 2: "🥈", 3: "🥉"}

        lines = []

        for row in rows:
            try:
                name = row[0].strip()

                # 👉 Position aus Sheet (wenn vorhanden)
                position = int(row[1]) if len(row) > 1 and row[1].isdigit() else None

                # 👉 Punkte (falls vorhanden dritte Spalte ODER berechnen)
                if len(row) > 2 and row[2].isdigit():
                    points = int(row[2])
                elif position:
                    # fallback points system
                    points_table = [25, 18, 15, 12, 10, 8, 6, 4, 2, 1]
                    points = points_table[position - 1] if position <= len(points_table) else 0
                else:
                    points = 0

                # 👉 Ranking Anzeige
                if position and position in medals:
                    pos = medals[position]
                elif position:
                    pos = f"{position:>2}."
                else:
                    pos = "??"

                line = f"{pos} {name:<18} | {points:>4}"
                lines.append(line)

            except:
                continue

        table = "\n".join(lines)

        embed = discord.Embed(
            title="🏆 GT7 Meisterschaft",
            description=f"```{table}```",
            color=discord.Color.gold()
        )

        embed.set_footer(text="MDC Racing League")

        await ctx.send(embed=embed)


async def setup(bot):
    await bot.add_cog(SheetView(bot))
