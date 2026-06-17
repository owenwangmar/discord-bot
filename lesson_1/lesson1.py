import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from shared import create_bot, load_token, run_bot, setup_on_ready

TOKEN = load_token()
client = create_bot()
setup_on_ready(client)


@client.event
async def on_message(message):
    if message.author == client.user:
        return
    else:
        await message.channel.send("%s" % message.content)


run_bot(client, TOKEN)
