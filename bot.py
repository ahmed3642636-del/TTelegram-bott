import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters
)

TOKEN = os.environ.get("BOT_TOKEN")
ADMIN_ID = int(os.environ.get("ADMIN_ID"))

# 
user_mode = {}

# /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🗣️ Confess", callback_data="confess")],
        [InlineKeyboardButton("📖 Read more", callback_data="read_more")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "Choose an option 👇",
        reply_markup=reply_markup
    )

# 
async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "confess":
        user_mode[query.from_user.id] = "confess"
        await query.message.reply_text(
            "✍️ Send your message now."
        )

    elif query.data == "read_more":
        await query.message.reply_text(
            "This space is for additional information.\n"
            "You can place any text, link, or explanation here."
        )

# 
async def receive_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    if user_mode.get(user.id) != "confess":
        return

    text = update.message.text

    log = (
        "📩 New confession received:\n\n"
        f"{text}\n\n"
        f"👤 Name: {user.first_name}\n"
        f"🆔 ID: {user.id}\n"
        f"🔗 Username: @{user.username if user.username else 'None'}"
    )

    await context.bot.send_message(
        chat_id=ADMIN_ID,
        text=log
    )

    await update.message.reply_text("🫶🏻")

    # 
    user_mode[user.id] = None

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(buttons))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, receive_message))
app.run_polling()

