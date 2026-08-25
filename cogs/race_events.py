import discord
from discord.ext import commands

active_events = {}


def build_embed(race):
    participants = race["participants"]
    max_slots = race["max"]

    if participants:
        names = "\n".join([f"<@{uid}>" for uid in participants])
    else:
        names = "Noch keine Fahrer"

    embed = discord.Embed(
        title=f"🏁 Renn-Event: {race['name']}",
        description="Klicke unten um dich an- oder abzumelden",
        color=discord.Color.orange()
    )

    embed.add_field(
        name=f"👥 Teilnehmer ({len(participants)}/{max_slots})",
        value=names,
        inline=False
    )

    return embed


class RaceView(discord.ui.View):
    def __init__(self, race_id):
        super().__init__(timeout=None)
        self.race_id = race_id

    async def update_message(self, interaction):
        race = active_events[self.race_id]
        embed = build_embed(race)
        await interaction.message.edit(embed=embed, view=self)

    @discord.ui.button(label="🏁 Anmelden", style=discord.ButtonStyle.green)
    async def join(self, interaction: discord.Interaction, button: discord.ui.Button):

        race = active_events[self.race_id]

        if interaction.user.id in race["participants"]:
            await interaction.response.send_message("Du bist bereits angemeldet.", ephemeral=True)
            return

        if len(race["participants"]) >= race["max"]:
            await interaction.response.send_message("Rennen ist voll ❌", ephemeral=True)
            return

        race["participants"].append(interaction.user.id)

        await interaction.response.defer()
        await self.update_message(interaction)

    @discord.ui.button(label="❌ Abmelden", style=discord.ButtonStyle.red)
    async def leave(self, interaction: discord.Interaction, button: discord.ui.Button):

        race = active_events[self.race_id]

        if interaction.user.id in race["participants"]:
            race["participants"].remove(interaction.user.id)

        await interaction.response.defer()
        await self.update_message(interaction)

    @discord.ui.button(label="📋 Grid erstellen", style=discord.ButtonStyle.blurple)
    async def grid(self, interaction: discord.Interaction, button: discord.ui.Button):

        race = active_events[self.race_id]
        participants = race["participants"]

        if not participants:
            await interaction.response.send_message("Keine Teilnehmer vorhanden.", ephemeral=True)
            return

        grid_text = "\n".join([f"{i+1}. <@{uid}>" for i, uid in enumerate(participants)])

        embed = discord.Embed(
            title=f"🏁 STARTAUFSTELLUNG – {race['name']}",
            description=grid_text,
            color=discord.Color.green()
        )

        await interaction.response.send_message(embed=embed)


class RaceEvents(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def race_create(self, ctx, *, name: str):
        """Erstellt ein Renn-Event mit 15 festen Plätzen"""

        race_id = len(active_events) + 1

        active_events[race_id] = {
            "name": name,
            "participants": [],
            "max": 15
        }

        race = active_events[race_id]
        embed = build_embed(race)

        view = RaceView(race_id)

        await ctx.send(embed=embed, view=view)


async def setup(bot):
    await bot.add_cog(RaceEvents(bot))
