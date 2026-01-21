from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "7574505620:AAHer6z7rOHZ7b_RkB45quBrY4ygkXC2zRM"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "🎮 *Selamat datang di situs resmi AGEN69!!*\n\n"
        "Rasakan sensasi permainan kelas dunia dan dapatkan berbagai promo menarik *UNLIMITED!!*\n\n"
        "Klik tombol di bawah ini untuk akses link resmi AGEN69!!\n\n"
        "📌 *Pusat Bantuan:* https://t.me/agen69ofc"
    )

    keyboard = [
        [
            InlineKeyboardButton(
                "🔥 DAFTAR & MASUK SEKARANG",
                url="https://heylink.me/login_agen69"
            )
        ],
        [
            InlineKeyboardButton(
                "💥 PROMO AGEN69 TANPA BATAS",
                url="https://heylink.me/slot-pragmatic-agen69"
            )
        ]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    await context.bot.send_photo(
        chat_id=update.effective_chat.id,
        photo=open("promo.jpg", "rb"),
        caption=text,
        reply_markup=reply_markup,
        parse_mode="Markdown"
    )

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    print("Bot aktif...")
    app.run_polling()
