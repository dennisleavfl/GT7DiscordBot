import discord
import database


def build_embed():
    data = database.get_standings()

    embed = discord.Embed(
        title="🏆 GT7 LIVE MEISTERSCHAFT",
        color=discord.Color.gold()
    )

    if not data:
        embed.description = "Keine Daten vorhanden."
        return embed

    text = ""

    for i, (name, points) in enumerate(data, start=1):
        text += f"**{i}.** {name} — {points} Punkte\n"

    embed.description = text
    return embed
