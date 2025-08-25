from datetime import datetime

from pyrogram import Client, filters
from pyrogram.types import Message

import config
import keyboards
import buttons
import custom_filters

bot = Client(
    api_id=config.API_ID,
    api_hash=config.API_HASH,
    bot_token="8251443092:AAG_JiRDk9tiRd4wblNmGVknYE83uRWnhQA",
    name="GB_BOsT"
)

@bot.on_message(filters=filters.command("random_film") | custom_filters.button_filter(buttons.random_movie_button))
async def random_film(client: Client, message: Message):
    await message.reply("Random film")

@bot.on_message(filters=filters.command("search_film") | custom_filters.button_filter(buttons.movie_by_name_button))
async def random_film(client: Client, message: Message):
    await message.reply("Search film")


@bot.on_message(filters=filters.command("start"))
async def start(client: Client, message: Message):
    await message.reply("Привет я - твой бот. Узнать про мои команды: /help",
                        reply_markup=keyboards.main_keyboard)

@bot.on_message(filters=filters.command("help") | custom_filters.button_filter(buttons.help_button))
async def help(client: Client, message: Message):
    commands = await client.get_bot_commands()
    text_commands = "Список доступных команд:\n\n"
    for command in commands:
        text_commands += f"/{command.command} - {command.description}\n"
    await message.reply(text_commands)

@bot.on_message(filters=filters.command("calc"))
async def start(client: Client, message: Message):
    user_math = message.text.split()
    num_a = int(user_math[1])
    num_b = int(user_math[3])
    operation = user_math[2]

    if operation == "+":
        await message.reply(f"{num_a} {operation} {num_b} = {num_a + num_b}")
    elif operation == "-":
        await message.reply(f"{num_a} {operation} {num_b} = {num_a - num_b}")
    elif operation == "/":
        await message.reply(f"{num_a} {operation} {num_b} = {num_a / num_b}")
    elif operation == "*":
        await message.reply(f"{num_a} {operation} {num_b} = {num_a * num_b}")


@bot.on_message(filters=filters.command("date_time") | custom_filters.button_filter(buttons.date_time_button))
async def date_time(client: Client, message: Message):
    date = datetime.now().date()
    time = datetime.now().time()

    chat_txt = (f"Дата: {date} \n"
                f"Время: {time}")
    await message.reply(chat_txt)


@bot.on_message(filters=filters.command("date") | custom_filters.button_filter(buttons.date_button))
async def date(client: Client, message: Message):
    date = datetime.now().date()
    chat_txt = (f"Дата: {date}")
    await message.reply(chat_txt)


@bot.on_message(filters=filters.command("time") | custom_filters.button_filter(buttons.time_button))
async def time(client: Client, message: Message):
    time = datetime.now().time()
    chat_txt = (f"Время: {time}")
    await message.reply(chat_txt)

@bot.on_message(filters=filters.command("setting") | custom_filters.button_filter(buttons.setting_button))
async def setting(client: Client, message: Message):
    await message.reply("Переход в настройки", reply_markup=keyboards.settings_keyboard)

@bot.on_message(filters=filters.command("back-arrow") | custom_filters.button_filter(buttons.back_button))
async def setting(client: Client, message: Message):
    await message.reply("Переход в главное меню", reply_markup=keyboards.main_keyboard)


@bot.on_message()
async def echo(client: Client, message: Message):
    user_info = (f"Сообщение пользователя: {message.text}\n"
                 f"Дата отправки {message.date}")
    await message.reply(user_info)


if __name__ == "__main__":
    bot.run()