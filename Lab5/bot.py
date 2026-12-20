import os
import telebot
from telebot import types

bot = telebot.TeleBot(os.environ["BOT_TOKEN"])


@bot.message_handler(commands=["start"])
def start(message):
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)

    keyboard.add("Университет", "Предметы")
    keyboard.add("Полезные ссылки", "О боте")

    bot.send_message(
        message.chat.id,
        "Привет! Выбери действие:",
        reply_markup=keyboard
    )


@bot.message_handler(content_types=["text"])
def answer(message):
    responses = {
        "Университет": "МГТУ им. Н. Э. Баумана, кафедра ИУ5.",
        "Предметы": "ПиКЯП, Электротехника, ТВиМС, Физика, МПК, ПМиОК, Системное программирование, Иностранный язык, Экология, ФКиС.",
        "Полезные ссылки": "https://bmstu.ru",
        "О боте": "Бот создан в рамках лабораторной работы №5 по ПиКЯП 26-27."
    }

    bot.send_message(
        message.chat.id,
        responses.get(message.text, "Выберите действие из меню.")
    )


if __name__ == "__main__":
    print("Бот запущен")
    bot.infinity_polling()
