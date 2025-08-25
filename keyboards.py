from pyrogram.types import ReplyKeyboardMarkup

import buttons


main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [buttons.date_time_button, buttons.help_button, buttons.time_button, buttons.date_button],
        [buttons.random_movie_button, buttons.movie_by_name_button],
        [buttons.setting_button],
    ],
    resize_keyboard=True
)

settings_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [buttons.back_button],
    ],
    resize_keyboard=True
)
