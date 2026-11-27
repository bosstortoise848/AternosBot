import os
import discord
from discord import app_commands

TOKEN = os.getenv("DISCORD_TOKEN")
ROLE_ID = int(os.getenv("ALLOWED_ROLE_ID", "0"))

bot = discord.Client(intents=discord.Intents.default())
tree = app_commands.CommandTree(bot)

@tree.command(name="start", description="Open Aternos")
async def start(interaction: discord.Interaction):
    if not any(role.id == ROLE_ID for role in interaction.user.roles):
        await interaction.response.send_message(
            "Permission denied!", ephemeral=True
        )
        return

    view = discord.ui.View()
    view.add_item(discord.ui.Button(
        label="Open Aternos",
        url="https://aternos.org/servers/"
    ))

    await interaction.response.send_message(
        "Start your Minecraft server here:",
        view=view,
        ephemeral=True
    )

@bot.event
async def on_ready():
    await tree.sync()
    print("Aternos Bot is online!")

bot.run(TOKEN)
