import os
import discord
from discord import app_commands

TOKEN = os.getenv("DISCORD_BOT_TOKEN")


class AMVGGManager(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        # Registreer de slash-commands bij Discord.
        await self.tree.sync()


bot = AMVGGManager()


@bot.event
async def on_ready():
    print(f"AMVGG Manager is online: {bot.user}")


@bot.tree.command(name="status", description="Bekijk de status van AMVGG Manager")
async def status(interaction: discord.Interaction):
    await interaction.response.send_message(
        "AMVGG Manager is online! De Discord-koppeling werkt.",
        ephemeral=True,
    )


@bot.tree.command(name="accounts", description="Bekijk je gekoppelde AMVGG-accounts")
async def accounts(interaction: discord.Interaction):
    await interaction.response.send_message(
        "Er zijn nog geen AMVGG-accounts gekoppeld.",
        ephemeral=True,
    )


@bot.tree.command(name="filters", description="Bekijk je ingestelde filters")
async def filters(interaction: discord.Interaction):
    await interaction.response.send_message(
        "Er zijn nog geen filters ingesteld.",
        ephemeral=True,
    )


if not TOKEN:
    raise RuntimeError(
        "DISCORD_BOT_TOKEN ontbreekt. Stel deze in als omgevingsvariabele voordat je bot.py start."
    )

bot.run(TOKEN)
