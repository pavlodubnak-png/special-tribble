from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, CommandHandler, CallbackQueryHandler, CallbackContext

TOKEN = "8357599561:AAE-VsDK_c-adF8e0XUtVBupDBXewmik554"

products = {
    1: {
        'name': 'Платье красное',
        'photo': 'https://example.com/images/dress_red.jpg',
        'price': 2500
    },
    2: {
        'name': 'Юбка голубая',
        'photo': 'https://example.com/images/skirt_blue.jpg',
        'price': 1800
    },
    3: {
        'name': 'Сумка кожаная',
        'photo': 'https://example.com/images/leather_bag.jpg',
        'price': 3200
    }
}

user_cart = {}

def start(update, context):
    update.message.reply_text(
        "Добро пожаловать! Введите /catalog для просмотра товаров."
    )

def catalog(update, context):
    keyboard = []
    for pid, p in products.items():
        keyboard.append([InlineKeyboardButton(f"{p['name']} - {p['price']} руб.", callback_data=f"show_{pid}")])
    reply_markup = InlineKeyboardMarkup(keyboard)
    update.message.reply_text("Выберите товар:", reply_markup=reply_markup)

def button(update, context):
    query = update.callback_query
    query.answer()
    data = query.data

    if data.startswith('show_'):
        pid = int(data.split('_')[1])
        product = products[pid]
        query.message.reply_photo(
            photo=product['photo'],
            caption=f"{product['name']}\nЦена: {product['price']} руб."
        )
        keyboard = [[InlineKeyboardButton("Добавить в корзину", callback_data=f"add_{pid}")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        query.message.reply_text("Добавить в корзину?", reply_markup=reply_markup)

    elif data.startswith('add_'):
        pid = int(data.split('_')[1])
        user_id = query.from_user.id
        user_cart.setdefault(user_id, [])
        user_cart[user_id].append(products[pid])
        query.edit_message_text("Товар добавлен в корзину!")

def show_cart(update, context):
    user_id = update.message.from_user.id
    cart = user_cart.get(user_id, [])
    if not cart:
        update.message.reply_text("Ваша корзина пуста.")
    else:
        total = sum(item['price'] for item in cart)
        message = "Ваши товары:\n"
        for item in cart:
            message += f"- {item['name']}: {item['price']} руб.\n"
        message += f"Общая сумма: {total} руб."
        update.message.reply_text(message)

def main():
    updater = Updater(TOKEN, use_context=True)
    dispatcher = updater.dispatcher

    dispatcher.add_handler(CommandHandler('start', start))
    dispatcher.add_handler(CommandHandler('catalog', catalog))
    dispatcher.add_handler(CommandHandler('cart', show_cart))
    dispatcher.add_handler(CallbackQueryHandler(button))

    updater.start_polling()
    updater.idle()

if __name__ == '__main__':
    main()
