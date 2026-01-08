import telebot
from telebot import types

bot = telebot.TeleBot('8128212734:AAEjMZNrCjfByrcJ-QZl3JXRy8_Fu_GjeF0')
wallet = 'UQBDcTrdHskPmyA4EY2Q2T5hz7Md_T5iGfIWgwrWx-zITpsm'

@bot.message_handler(commands=['start'])
def start(m):
    markup = types.InlineKeyboardMarkup()
    markup.row(
        types.InlineKeyboardButton('🔑 Функции', callback_data='func'),
        types.InlineKeyboardButton('👤 Профиль', callback_data='profile')
    )
    markup.row(
        types.InlineKeyboardButton('🏪 Магазин', callback_data='shop')
    )
    bot.send_message(m.chat.id, 'Выберите:', reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def buttons(call):
    if call.data == 'shop':
        markup = types.InlineKeyboardMarkup()
        markup.row(types.InlineKeyboardButton('5$ навсегда', callback_data='buy'))
        markup.row(types.InlineKeyboardButton('🔙 Назад', callback_data='back'))
        bot.edit_message_text('Магазин:', call.message.chat.id, call.message.message_id, reply_markup=markup)
    
    elif call.data == 'buy':
        text = f'Переведите 5$ USDT (TRC20) на:\n\n<code>{wallet}</code>\n\nПосле оплаты нажмите ✅'
        markup = types.InlineKeyboardMarkup()
        markup.row(types.InlineKeyboardButton('✅ Я оплатил', callback_data='paid'))
        bot.edit_message_text(text, call.message.chat.id, call.message.message_id, parse_mode='HTML', reply_markup=markup)
    
    elif call.data == 'paid':
        bot.answer_callback_query(call.id, '❌ Платеж не найден', show_alert=True)
    
    elif call.data == 'back':
        start(call.message)

print('БОТ ЗАПУЩЕН!')
bot.polling(none_stop=True)
