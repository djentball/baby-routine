import logging
import sys

from aiogram.types import BotCommand, BotCommandScopeChat
from aiohttp import web
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.webhook.aiohttp_server import SimpleRequestHandler, setup_application
from config.host_config import *
from handlers.handlers import router


async def on_startup(bot: Bot) -> None:
    await bot.set_webhook(f"{BASE_WEBHOOK_URL}{WEBHOOK_PATH}", secret_token=WEBHOOK_SECRET)
    await bot.send_message(BOT_CHAT_ID, 'Бот перезапустився\n\n/start')
    await bot.send_message(CHANEL_CHAT_ID, 'Бот перезапустився\n\n/start')


async def on_shutdown(bot: Bot) -> None:
    await bot.send_message(BOT_CHAT_ID, 'Бот перезавантажується для оновлення')
    await bot.send_message(CHANEL_CHAT_ID, 'Бот перезавантажується для оновлення')


async def bot_commands(bot: Bot) -> None:
    bot_commands = [
        BotCommand(command='/start', description='Старт бота'),
        BotCommand(command='/id', description='Ідентифікатор чату'),
        BotCommand(command='/sleeping', description='Загальний час сну'),
        BotCommand(command='/diaper', description='К-ть замін'),
    ]
    scope = BotCommandScopeChat(chat_id=CHANEL_CHAT_ID)
    await bot.set_my_commands(bot_commands, scope=scope)


def main() -> None:
    dp = Dispatcher()
    dp.include_router(router)
    dp.startup.register(on_startup)
    dp.startup.register(bot_commands)
    dp.shutdown.register(on_shutdown)
    bot = Bot(TOKEN, parse_mode=ParseMode.HTML)
    app = web.Application()
    webhook_requests_handler = SimpleRequestHandler(
        dispatcher=dp,
        bot=bot,
        secret_token=WEBHOOK_SECRET,
    )

    webhook_requests_handler.register(app, path=WEBHOOK_PATH)
    setup_application(app, dp, bot=bot)
    web.run_app(app, host=WEB_SERVER_HOST, port=WEB_SERVER_PORT)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    main()
