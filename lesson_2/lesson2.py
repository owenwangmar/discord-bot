import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from shared import create_bot, load_token, run_bot, setup_on_ready

TOKEN = load_token()
client = create_bot()
setup_on_ready(client)

run_bot(client, TOKEN)
