from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# TOKENNI SHU YERGA QO'YING
TOKEN = "8301712601:AAFa8zP-8xhyhNNqh9H_qV3UU6446Bi0Ho4"

rated_users = set()

# ❌ /start bo'sh (hech narsa qilmaydi)
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    return

# ✅ /rate ishlaydi
async def rate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    if user_id in rated_users:
        await update.message.reply_text("Siz allaqachon baho bergansiz ❌")
        return

    keyboard = [
        [
            InlineKeyboardButton("⭐ 1", callback_data="1"),
            InlineKeyboardButton("⭐ 2", callback_data="2"),
        ],
        [
            InlineKeyboardButton("⭐ 3", callback_data="3"),
            InlineKeyboardButton("⭐ 4", callback_data="4"),
        ],
        [
            InlineKeyboardButton("⭐ 5", callback_data="5"),
        ],
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("Botni baholang:", reply_markup=reply_markup)


async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user_id = query.from_user.id

    await query.answer()

    if user_id in rated_users:
        await query.edit_message_text("Siz allaqachon baho bergansiz ❌")
        return

    rated_users.add(user_id)

    await query.edit_message_text(f"Rahmat! Siz {query.data} ⭐ berdingiz")


app = ApplicationBuilder().token(TOKEN).build()

# handlerlar
app.add_handler(CommandHandler("start", start))  # bo'sh
app.add_handler(CommandHandler("rate", rate))    # ishlaydi
app.add_handler(CallbackQueryHandler(button))

app.run_polling()
