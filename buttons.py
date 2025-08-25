from pyrogram.types import KeyboardButton
from pyrogram import emoji

back_button = KeyboardButton(f"{emoji.BACK_ARROW} Назад")


# Кнопки главного меню
date_time_button = KeyboardButton(f"{emoji.CALENDAR} Дата/Время")
help_button = KeyboardButton(f"{emoji.WHITE_QUESTION_MARK} Помощь")
setting_button = KeyboardButton(f"{emoji.GEAR} Настройки")
time_button = KeyboardButton(f"{emoji.ALARM_CLOCK} Время")
date_button = KeyboardButton(f"{emoji.SUSHI} Дата")

random_movie_button = KeyboardButton(f"{emoji.FILM_PROJECTOR} Рандомный филь")
movie_by_name_button = KeyboardButton(f"{emoji.FILM_PROJECTOR} Фильм по названию")



