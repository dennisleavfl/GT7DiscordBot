import discord
from discord.ext import commands
import config


class Welcome(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_member_join(self, member):
        """Wird ausgeführt wenn jemand dem Server beitritt"""

        channel = member.guild.get_channel(config.WELCOME_CHANNEL_ID)

        if not channel:
            return

        embed = discord.Embed(
            title="👋 Willkommen bei MDC Racing League!",
            description=f"Hey {member.mention}, schön dass du dabei bist! 🏁",
            color=discord.Color.green()
        )

        embed.add_field(
            name="📜 Regeln",
            value="Bitte lies dir die Regeln im Channel <#1540454755782893648> durch.",
            inline=False
        )

        embed.add_field(
            name="📝 Registrierung",
            value="Registriere dich mit `!registrieren DeinName` um an Rennen teilzunehmen.",
            inline=False
        )

        embed.add_field(
            name="🏁 Rennkalender",
            value="Alle Rennen findest du hier: <#944005102585405440>",
            inline=False
        )

        embed.add_field(
            name="💬 Community",
            value="Stell dich gerne vor und hab Spaß mit der Community!",
            inline=False
        )

        embed.set_footer(text="MDC Racing League")
        embed.set_thumbnail(url=member.display_avatar.url)

        await channel.send(embed=embed)


async def setup(bot):
    await bot.add_cog(Welcome(bot))
