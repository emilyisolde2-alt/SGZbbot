import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

WELCOME = (
    "👋 Welcome to SB24GZ!\n\n"
    "This is a free educational bot to learn Baccarat rules and basics.\n\n"
    "Choose below to start:"
)

RULES = (
    "📘 Basic Rules:\n\n"
    "• Goal: get closest to 9\n"
    "• 10, J, Q, K = 0\n"
    "• A = 1\n"
    "• Cards 2-9 = face value\n"
    "• Last digit counts (15 = 5)"
)

TERMS = (
    "📖 Terms:\n\n"
    "• Natural = 8 or 9\n"
    "• Stand = no more cards\n"
    "• Hit = draw a card\n"
    "• Tie = same total"
)

ABOUT = (
    "ℹ️ About:\n\n"
    "SB24GZ is an educational bot.\n"
    "No gambling. No payments. Just learning."
)

def menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📘 Rules", callback_data="rules")],
        [InlineKeyboardButton("📖 Terms", callback_data="terms")],
        [InlineKeyboardButton("ℹ️ About", callback_data="about")],
    ])

def back():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("⬅️ Back", callback_data="menu")]
    ])

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(WELCOME, reply_markup=menu())

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()

    if q.data == "rules":
        await q.edit_message_text(RULES, reply_markup=back())
    elif q.data == "terms":
        await q.edit_message_text(TERMS, reply_markup=back())
    elif q.data == "about":
        await q.edit_message_text(ABOUT, reply_markup=back())
    elif q.data == "menu":
        await q.edit_message_text(WELCOME, reply_markup=menu())

def main():
    token = os.environ["TELEGRAM_BOT_TOKEN"]
    app = ApplicationBuilder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))
    app.run_polling()

if __name__ == "__main__":
    main()
