from dotenv import load_dotenv
from os import getenv
load_dotenv()

class BotConfig:
    BOT_TOKEN = getenv("BOT_TOKEN")

class ENV:
    bot = BotConfig()
