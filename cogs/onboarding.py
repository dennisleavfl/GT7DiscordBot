import discord
from discord.ext import commands
import config

MEMBER_ROLE_ID = config.MEMBER_ROLE_ID
WELCOME_CHANNEL_ID = config.WELCOME_CHANNEL_ID


class RulesView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="📜 Regeln akzeptieren", style=discord.ButtonStyle.green)
    async def accept(self, interaction: discord.Interaction, button: discord.ui.Button):

        role = interaction.guild.get_role(MEMBER_ROLE_ID)

        if role:
            await interaction.user.add_roles(role)

        await interaction.response.send_message(
            "✅ Regeln akzeptiert! Willkommen in der GT7 Liga.",
            ephemeral=True
        )

        channel = interaction.guild.get_channel(WELCOME_CHANNEL_ID)

        if channel:
            await channel.send(
                f"🏁 Willkommen {interaction.user.mention}!"
            )


class Onboarding(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def regeln(self, ctx):

        embed = discord.Embed(
            title="🏁 GT7 Liga Regeln",
            description=config.RULES_TEXT,
            color=discord.Color.red()
        )

        await ctx.send(embed=embed, view=RulesView())


async def setup(bot):
    await bot.add_cog(Onboarding(bot))
