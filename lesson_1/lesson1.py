import logging
import os
import sys

import discord
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("discord-bot")

TOKEN = os.getenv("DISCORD_TOKEN", "")
if not TOKEN or TOKEN == "YOUR TOKEN HERE":
    logger.error(
        "DISCORD_TOKEN is not set. "
        "Create a .env file with DISCORD_TOKEN=<your token> or export it as an environment variable."
    )
    sys.exit(1)

GUILD = os.getenv("DISCORD_GUILD")
if not GUILD:
    logger.warning(
        "DISCORD_GUILD is not set. The bot will connect but won't filter by guild."
    )

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)


@client.event
async def on_ready():
    for guild in client.guilds:
        logger.info(
            "%s is connected to the following guild: %s (id: %s)",
            client.user,
            guild.name,
            guild.id,
        )


@client.event
async def on_message(message):
    if message.author == client.user:
        return
    try:
        await message.channel.send("%s" % message.content)
    except discord.Forbidden:
        logger.error(
            "Missing permissions to send message in #%s (guild: %s)",
            message.channel,
            message.guild,
        )
    except discord.HTTPException as exc:
        logger.error(
            "Failed to send message in #%s: %s",
            message.channel,
            exc,
        )


@client.event
async def on_error(event, *args, **kwargs):
    logger.exception("Unhandled exception in event '%s'", event)


try:
    client.run(TOKEN)
except discord.LoginFailure:
    logger.error(
        "Authentication failed — the DISCORD_TOKEN is invalid or has been revoked."
    )
    sys.exit(1)
except discord.HTTPException as exc:
    logger.error("HTTP error while connecting to Discord: %s", exc)
    sys.exit(1)
except Exception:
    logger.exception("Unexpected error while running the bot")
    sys.exit(1)
