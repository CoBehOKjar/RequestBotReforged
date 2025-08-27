# Imports?
import os
import discord
from discord.ext import commands
from discord import app_commands
from dotenv import load_dotenv

#? Bot launch params
load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')
GUILD_ID = discord.Object(id=948839820086640671) #TODO Добавить сервер в БД
intents = discord.Intents().all() #TODO Настроить только необходимые права

#? Creating a bot
class TestBot(commands.Bot):
    async def on_ready(self):
        print(f'Bot {self.user} is ready!')

        #. Syncing slash commands with guild
        try:
            guild = GUILD_ID
            synced = await self.tree.sync(guild=guild)
            print(f'Synced {len(synced)} commands to guild {guild.id}')
        except Exception as e:
            print(f'Error syncing: {e}')

bot = TestBot(command_prefix='>>', intents=intents)


# class InvalidStemLink(discord.ui.View):
#     @discord.ui.button(label="All ok, this isnt steam", style=discord.ButtonStyle.green)
#     async def button_to_mods(self, interaction, button):
#         await interaction.response.send_message("Sended to moderation!")
    
#     @discord.ui.button(label="Not ok, cancel request", style=discord.ButtonStyle.red)
#     async def button_cancell(self, interaction, button):
#         await interaction.response.send_message("Request cancelled!")


#* User commands
@bot.tree.command(name='reqtest', description='Test of request', guild=GUILD_ID)
async def reqTest(interaction: discord.Interaction):
    await interaction.response.send_message('It works!')

#. Mod commands

#! Admin commands

bot.run(TOKEN)