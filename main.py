


from telebot import TeleBot

bot = TeleBot("8681641300:AAHI09B-JRIsZhn31AtvcoGiNJ4QcGQc8Nk")

@bot.message_handler(commands=["start"])
def start(salom):
    bot.reply_to(salom, "Assalomu alaykum uxlashlik yaxshi ish em...")

@bot.message_handler(commands=["qizlar"])
def qizlar(salom):
    bot.reply_to(salom, "Qizlar 5 dona")

@bot.message_handler(commands=["bollar"])
def bollar(salom):
    bot.reply_to(salom, "Bollar 7 dona")

bot.infinity_polling()