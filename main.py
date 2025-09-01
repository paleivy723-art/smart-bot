import os
from telegram import ReplyKeyboardMarkup
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters

# Get token from Railway environment variable
TOKEN = os.getenv("TELEGRAM_TOKEN")

# Start command
def start(update, context):
    keyboard = [["🏡 Land Listings", "📞 Contact"], ["❓ FAQ", "💰 Pricing"]]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    update.message.reply_text(
        "👋 Welcome to *Land Deals Kenya Bot*!\n\n"
        "Use the menu below to explore our services:",
        parse_mode="Markdown",
        reply_markup=reply_markup
    )

# Handle messages
def handle_message(update, context):
    text = update.message.text

    if text == "🏡 Land Listings":
        update.message.reply_text(
            "📍 *Available Plots:*\n\n"
            "1. Kajiado – 50x100 (KES 650k)\n"
            "2. Kitengela – 1/4 acre (KES 1.5M)\n"
            "3. Juja – 1/8 acre (KES 500k)\n",
            parse_mode="Markdown"
        )

    elif text == "📞 Contact":
        update.message.reply_text(
            "☎️ Call us: +254 700 000 000\n"
            "📧 Email: sales@landdeals.co.ke"
        )

    elif text == "❓ FAQ":
        update.message.reply_text(
            "🔹 *Do you offer installment payments?*\nYes, up to 12 months.\n\n"
            "🔹 *Do plots have title deeds?*\nYes, all are genuine and verified.\n",
            parse_mode="Markdown"
        )

    elif text == "💰 Pricing":
        update.message.reply_text(
            "💰 Price Range:\n\n"
            "Kajiado – from 650k\n"
            "Kitengela – from 1.5M\n"
            "Juja – from 500k"
        )

    else:
        update.message.reply_text("Please use the menu below 👇")

# Main function
def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(MessageHandler(Filters.text, handle_message))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
