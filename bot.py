import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

WELCOME = (
    "🍀 Welcome to SB24 - Lucky24!\n\n"
    "This is a free educational bot.\n\n"
    "Choose below to continue:"
)

INFO = (
    "📘 Info:\n\n"
    "SB24 - Lucky24 is a free educational resource bot.\n"
    "No gambling. No payments. Just learning and updates."
)

TIPS = (
    "💡 Tips:\n\n"
    "• Read the basics first\n"
    "• Learn the terms\n"
    "• Keep it simple and fun"
)

ABOUT = (
    "ℹ️ About SB24 - Lucky24:\n\n"
    "Educational bot only.\n"
    "No real-money features."
)

def menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📘 Info", callback_data="info")],
        [InlineKeyboardButton("💡 Tips", callback_data="tips")],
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

    if q.data == "info":
        await q.edit_message_text(INFO, reply_markup=back())
    elif q.data == "tips":
        await q.edit_message_text(TIPS, reply_markup=back())
    elif q.data == "about":
        await q.edit_message_text(ABOUT, reply_markup=back())
    elif q.data == "menu":
        await q.edit_message_text(WELCOME, reply_markup=menu())

def main():
    token = os.environ["LUCKY24_BOT_TOKEN"]
    app = ApplicationBuilder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))
    app.run_polling()

if __name__ == "__main__":
    main()
