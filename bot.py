from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, InputFile
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8673841543:AAFtJjsHMTg1w1ssRGEH-KcaIxbWNWFaP3g"
CHANNEL = "@charos_tuxtamurotova_blog"

PDF_FILE = "kitob.pdf"
AUDIO_FILE = "kitob.mp3"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    try:
        member = await context.bot.get_chat_member(CHANNEL, user_id)

        if member.status in ["member", "administrator", "creator"]:
            await send_content(update.effective_chat.id, context)

        else:
            keyboard = InlineKeyboardMarkup([
                [InlineKeyboardButton("📢 Kanalga obuna bo‘lish", url=f"https://t.me/{CHANNEL[1:]}")],
                [InlineKeyboardButton("✅ Tekshirish", callback_data="check")]
            ])

            await update.message.reply_text(
                "❌ Avval kanalga obuna bo‘ling va keyin 'Tekshirish' tugmasini bosing.",
                reply_markup=keyboard
            )

    except Exception as e:
        await update.message.reply_text("❌ Kanalni tekshirib bo‘lmadi. Bot admin ekanligini tekshiring.")


async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    user_id = query.from_user.id

    try:
        member = await context.bot.get_chat_member(CHANNEL, user_id)

        if member.status in ["member", "administrator", "creator"]:
            await query.edit_message_text("✅ Kanal a’zoligingiz tasdiqlandi!")

            await send_content(query.message.chat_id, context)

        else:
            await query.edit_message_text("❌ Siz hali kanalga obuna bo‘lmadingiz.")

    except:
        await query.edit_message_text("❌ Kanalni tekshirib bo‘lmadi. Bot admin ekanligini tekshiring.")


async def send_content(chat_id, context):
    await context.bot.send_document(chat_id, document=InputFile(PDF_FILE))
    await context.bot.send_audio(chat_id, audio=InputFile(AUDIO_FILE))


app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))

app.run_polling()