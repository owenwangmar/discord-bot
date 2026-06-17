import os

import discord
from dotenv import load_dotenv


def load_token(env_key="BOT_TOKEN"):
    """Load environment variables and return the bot token."""
    load_dotenv()
    token = os.getenv(env_key)
    if token is None:
        raise ValueError(
            f"Environment variable '{env_key}' is not set. "
            "Please add it to your .env file."
        )
    return token


def create_bot(intents=None):
    """Create and return a discord.Client with the given intents."""
    if intents is None:
        intents = discord.Intents.default()
        intents.message_content = True
    return discord.Client(intents=intents)


def setup_on_ready(client):
    """Attach a standard on_ready handler that logs connected guilds."""

    @client.event
    async def on_ready():
        for guild in client.guilds:
            print(
                f"{client.user} is connected to the following guild:\n"
                f"{guild.name}(id: {guild.id})"
            )

    return client


def run_bot(client, token):
    """Start the bot with the given token."""
    client.run(token)
