from aiogram import Dispatcher
from apps.getenv import ENV
from apps.handlers.sections import section_router

TOKEN = ENV.bot.BOT_TOKEN
dp = Dispatcher()

dp.include_router(section_router)