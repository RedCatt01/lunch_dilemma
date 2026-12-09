import os
import random
import telebot
from telebot import apihelper

# --- НАСТРОЙКИ ---
TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = int(os.environ["CHAT_ID"])  # ID чата (обязательно с минусом)

# Получаем username бота автоматически один раз при запуске
BOT_USERNAME = f"@{bot.get_me().username}".lower()

# Список ресторанов
RESTS = [
    'Кореана🐉', 
    'Ипполит🥸',
    'Хачапури и вино🍷', 
    'Паста и вино🍝', 
    'Бюро🍔🍔',  
    'Чуфаня🥡'
]

# Пул для сообщения
MESS = [
    'Сегодня хороший день для обеда. Я уже выбрал место:',
    'Какой чудесный день! Какой чудесный пень! Какой чудесный я и место для обеда!',
    'Работа работой, а обед по расписанию!',
    'Работа не волк, волк - это ходить на обед.',
    'Чтобы мощность голода не превышала паспортных значений, необходимо уменьшить потери каллорий.',
    'Объявляю сБОУр на обед!'
]

# Настройки опроса
POLL_QUESTION = "Обед в 14?"
POLL_OPTIONS_1 = ["Я", "Не я"]
POLL_OPTIONS_2 = ["Да!!", "Не да"]
POLL_OPTIONS_3 = ["Иду", "Не иду"]
POLL_OPTIONS_4 = ["Конечно", "Нет"]
POLL_OPTIONS_5 = ["Поехали!", "Неа"]
POLL_OPTIONS_6 = ["+", "-"]
POLL_OPTIONS_7 = ["Есс", "Не сегодня"]
POLL_POLL_OPTIONS = [
    POLL_OPTIONS_1, 
    POLL_OPTIONS_2, 
    POLL_OPTIONS_3, 
    POLL_OPTIONS_4, 
    POLL_OPTIONS_5, 
    POLL_OPTIONS_6, 
    POLL_OPTIONS_7
    ]
IS_ANONYMOUS = False  # False — видно, кто как проголосовал; True — анонимно

# ---МАГИЯ РАНДОМА---

# Рабочие списки и память последнего выданного элемента для каждого списка
pools = {
    "rests": {"items": [], "last": None},
    "mess": {"items": [], "last": None},
    "polls": {"items": [], "last": None},
}

def get_next_item(key, original_list):
  pool = pools[key]["items"]
  last_item = pools[key]["last"]

  if not pool:
    pool.extend(original_list)
    random.shuffle(pool)

    # Защита на стыке кругов:
    # .pop() возьмёт элемент с конца (pool[-1]). Если он равен прошлому и в списке > 1 элемента,
    # меняем его местами с самым первым элементом (pool[0]).
    if len(pool) > 1 and pool[-1] == last_item:
      pool[0], pool[-1] = pool[-1], pool[0]

  chosen = pool.pop()
  pools[key]["last"] = chosen
  return chosen

# ----ОТПРАВКА----

bot = telebot.TeleBot(TOKEN)

# Обработчик упоминаний
@bot.message_handler(
    func=lambda message: message.text and BOT_USERNAME in message.text.lower()
)
def handle_mention(message):
  bot.reply_to(message, "Я на связи! Чем помочь?")
    # 1. Выбираем случайный ресторан и отправляем в чат
    chosen_rest= get_next_item(unused_rests, RESTS)
    chosen_mess= get_next_item(unused_mess, MESS)
    bot.send_message(CHAT_ID, f"{chosen_mess}\n{chosen_rest}")
    
    # 2. Отправляем опрос
    POLL_OPTIONS = get_next_item(unused_polls, POLL_POLL_OPTIONS)
    bot.send_poll(
      chat_id=CHAT_ID,
      question=POLL_QUESTION,
      options=POLL_OPTIONS,
      is_anonymous=IS_ANONYMOUS,
    )

if __name__ == "__main__":
  # Бот работает постоянно и ждёт упоминаний в чате
  bot.infinity_polling(skip_pending=True)

print(f"Бот запущен!")
print("Сообщение и опрос успешно отправлены!")
