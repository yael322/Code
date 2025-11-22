import telebot
import random
from random import choice
from settings import TG_API_TOKEN



bot = telebot.TeleBot(TG_API_TOKEN)

# Шаблон обработчика
# @bot.message_handler(<критерий обработки>)
# def func(message)
# ...

# Обработчик команды 
@bot.message_handler(commands=['start']) # /start
def start_command(message):
    bot.send_message(message.chat.id, 'Привет! Я твой бот.')

# Обработчик типа сообщения 
@bot.message_handler(content_types=['sticker']) # ['audio', 'photo', 'voice', 'video', 'document', 'text', 'location', 'contact', 'sticker']
def handle_sticker(message):
    bot.reply_to(message, 'Ого, классный стикер!')

# Обработчик с собственныим критерием 
@bot.message_handler(func=lambda message: True)
def copy_command(message):
    bot.reply_to(message, message.text)

@bot.message_handler(commands=['randomfact'])
def random_fact(message):
    facts = ['По площади Россия примерно в 1,8 раза больше США.','Когда-то существовали слова «уклюжий» и «дуг».','В русском языке есть слова, которых большинство людей не знает, например, «зряшный», «посюсторонний» и «надысь».','На букву «й» начинается всего 74 слова']
    bot.send_message(message.chat.id, random.choice(facts))




bot.infinity_polling() # bot.polling()
