from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

# =====================
# CONFIG (metti i tuoi)
# =====================
TOKEN = "7722253451:AAEC2IvGt6RdWZgxYcbeMeIei0E4FprlUfs"

# Incolla qui il file_id del VIDEO (quello dentro "video": { "file_id": "..." })
VIDEO_FILE_ID = "BAACAgEAAxkBAAMgaahLZ_XFkmo4PRLkVQWNVtdKfeMAApQHAAL88khFH_1cEpx_c286BA"

MENU_PHOTO_ID="AgACAgQAAxkBAANOaahUAonCR5fMJhcIpfK1lEplxn0AAvIMaxu9PUBRYyzSwzCT7-0BAAMCAAN4AAM6BA"

# Listino prezzi Hash
PRICE_LIST = [
    ("0.5g", "5€"),
    ("1g", "10€"),
    ("2.5g", "20€"),
]

# =====================
# TESTI + TASTIERE
# =====================
def menu_caption() -> str:
    return (
        "🔥 *BENVENUTO NEL MENÙ*\n\n"
        "Scegli una categoria qui sotto 👇"
    )

def main_menu_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🍫 HASH", callback_data="hash")],
    ])
def main_menu_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🍫 DRY SIFT", callback_data="hash")],
    ])

def prices_text() -> str:
    lines = ["💰 *Listino prezzi Hash*\n"]
    for name, price in PRICE_LIST:
        lines.append(f"• *{name}* — {price}")
    lines.append("\n DM @rebbelplug FOR INFO")
    return "\n".join(lines)

def back_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("⬅️ Indietro", callback_data="back")]
    ])

# =====================
# HANDLERS
# =====================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Invia la foto menu con bottoni."""
    try:
        await context.bot.send_photo(
            chat_id=update.effective_chat.id,
            photo=MENU_PHOTO_ID,
            caption=menu_caption(),
            reply_markup=main_menu_keyboard(),
            parse_mode="Markdown",
        )
    except Exception as e:
        print("Errore start:", e)
        await update.message.reply_text("Errore nell'invio del menu. Controlla MENU_PHOTO_ID.")

async def on_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    try:
        if query.data == "hash":
            # 1) manda prima il video
            await context.bot.send_video(
                chat_id=query.message.chat_id,
                video=VIDEO_FILE_ID,
                caption="🎬 Video Hash",
            )

            # 2) poi manda il listino come nuovo messaggio (così arriva dopo)
            await context.bot.send_message(
                chat_id=query.message.chat_id,
                text=prices_text(),
                reply_markup=back_keyboard(),
                parse_mode="Markdown",
            )

        elif query.data == "back":
            # Torna al menu: rimanda foto + bottoni (pulito e semplice)
            await context.bot.send_photo(
                chat_id=query.message.chat_id,
                photo=MENU_PHOTO_ID,
                caption=menu_caption(),
                reply_markup=main_menu_keyboard(),
                parse_mode="Markdown",
            )

    except Exception as e:
        print("Errore on_button:", e)
        # piccolo feedback all'utente se qualcosa va storto
        try:
            await context.bot.send_message(chat_id=query.message.chat_id, text="⚠️ Errore. Controlla gli ID (foto/video).")
        except:
            pass

# =====================
# MAIN
# =====================
def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(on_button))

    print("Bot avviato...")
    app.run_polling()

if __name__ == "__main__":
    main()