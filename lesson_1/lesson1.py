import discord
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv('DISCORD_TOKEN')
GUILD = os.getenv('DISCORD_GUILD')

if not TOKEN:
    raise ValueError("DISCORD_TOKEN environment variable is not set. "
                     "Create a .env file with DISCORD_TOKEN=your_token_here")

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

MAX_MESSAGE_LENGTH = 2000


@client.event
async def on_ready():
    for guild in client.guilds:
        print(
            f'{client.user} is connected to the following guild:\n'
            f'{guild.name}(id: {guild.id})'
        )


@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.author.bot:
        return

    content = message.content.strip()
    if not content:
        return

    content = content[:MAX_MESSAGE_LENGTH]

    if content.startswith(('!', '/', '.')):
        return

    await message.channel.send(content)

client.run(TOKEN)