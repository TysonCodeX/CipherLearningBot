import os
from dotenv import load_dotenv
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

from ciphers import (
    a1z26_encode,
    a1z26_decode,
    atbash,
    morse_encode,
    morse_decode,
)

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN is missing from .env")


# =========================
# MENUS
# =========================

def main_menu():
    keyboard = [
        [
            InlineKeyboardButton("🔢 A1Z26", callback_data="a1z26"),
            InlineKeyboardButton("🪞 Atbash", callback_data="atbash"),
        ],
        [
            InlineKeyboardButton("📻 Morse Code", callback_data="morse"),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


def a1z26_menu():
    keyboard = [
        [InlineKeyboardButton("📚 Learn", callback_data="a1_learn")],
        [
            InlineKeyboardButton("🔐 Encode", callback_data="a1_encode"),
            InlineKeyboardButton("🔓 Decode", callback_data="a1_decode"),
        ],
        [InlineKeyboardButton("🔙 Back", callback_data="main_menu")],
    ]
    return InlineKeyboardMarkup(keyboard)


def atbash_menu():
    keyboard = [
        [InlineKeyboardButton("📚 Learn", callback_data="atbash_learn")],
        [
            InlineKeyboardButton("🔐 Encode", callback_data="atbash_encode"),
            InlineKeyboardButton("🔓 Decode", callback_data="atbash_decode"),
        ],
        [InlineKeyboardButton("🔙 Back", callback_data="main_menu")],
    ]
    return InlineKeyboardMarkup(keyboard)


def morse_menu():
    keyboard = [
        [InlineKeyboardButton("📚 Learn", callback_data="morse_learn")],
        [
            InlineKeyboardButton("🔐 Encode", callback_data="morse_encode"),
            InlineKeyboardButton("🔓 Decode", callback_data="morse_decode"),
        ],
        [InlineKeyboardButton("🔙 Back", callback_data="main_menu")],
    ]
    return InlineKeyboardMarkup(keyboard)


def reply_navigation(back_callback):
    keyboard = [
        [
            InlineKeyboardButton("🔙 Back", callback_data=back_callback),
            InlineKeyboardButton("🏠 Main Menu", callback_data="main_menu"),
        ]
    ]
    return InlineKeyboardMarkup(keyboard)


# =========================
# START
# =========================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["mode"] = None

    await update.message.reply_text(
        "🧠 CipherQuest\n\n"
        "Choose a cipher:",
        reply_markup=main_menu()
    )


# =========================
# BUTTON HANDLER
# =========================

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    data = query.data

    if data == "main_menu":
        context.user_data["mode"] = None

        await query.edit_message_text(
            "🧠 CipherQuest\n\n"
            "Choose a cipher:",
            reply_markup=main_menu()
        )

    elif data == "a1z26":
        context.user_data["mode"] = None

        await query.edit_message_text(
            "🔢 A1Z26\n\nChoose an option:",
            reply_markup=a1z26_menu()
        )

    elif data == "a1_learn":
        context.user_data["mode"] = None

        await query.edit_message_text(
            "🔢 A1Z26 — EASY METHOD\n\n"
            "A1Z26 changes each letter into its alphabet position.\n\n"
            "💡 Easy shortcut:\n"
            "A = 1\n"
            "E = 5\n"
            "J = 10\n"
            "O = 15\n"
            "T = 20\n"
            "Y = 25\n\n"
            "🧠 Trick:\n"
            "Use these as anchor points and count forward or backward.\n\n"
            "Example:\n"
            "H = 8\n"
            "M = 13\n"
            "R = 18\n"
            "W = 23\n"
            "Z = 26\n\n"
            "HELLO → 8 5 12 12 15",
            reply_markup=reply_navigation("a1z26")
        )

    elif data == "a1_encode":
        context.user_data["mode"] = "a1_encode"

        await query.edit_message_text(
            "🔐 A1Z26 — Encode\n\n"
            "Send text to encode.\n\n"
            "Example:\n"
            "HELLO → 8 5 12 12 15",
            reply_markup=reply_navigation("a1z26")
        )

    elif data == "a1_decode":
        context.user_data["mode"] = "a1_decode"

        await query.edit_message_text(
            "🔓 A1Z26 — Decode\n\n"
            "Send A1Z26 numbers to decode.\n\n"
            "Example:\n"
            "8 5 12 12 15 → HELLO",
            reply_markup=reply_navigation("a1z26")
        )

    elif data == "atbash":
        context.user_data["mode"] = None

        await query.edit_message_text(
            "🪞 Atbash\n\nChoose an option:",
            reply_markup=atbash_menu()
        )

    elif data == "atbash_learn":
        context.user_data["mode"] = None

        await query.edit_message_text(
            "🪞 ATBASH — EASY METHOD\n\n"
            "Atbash reverses the alphabet.\n\n"
            "💡 Easy formula:\n"
            "Opposite letter = 27 − alphabet position\n\n"
            "🔑 Anchor pairs:\n"
            "A ↔ Z\n"
            "E ↔ V\n"
            "J ↔ Q\n"
            "O ↔ L\n"
            "T ↔ G\n"
            "Y ↔ B\n\n"
            "Example:\n"
            "HELLO → SVOOL",
            reply_markup=reply_navigation("atbash")
        )

    elif data == "atbash_encode":
        context.user_data["mode"] = "atbash"

        await query.edit_message_text(
            "🔐 Atbash — Encode\n\n"
            "Send text to encode.\n\n"
            "Example:\n"
            "HELLO → SVOOL",
            reply_markup=reply_navigation("atbash")
        )

    elif data == "atbash_decode":
        context.user_data["mode"] = "atbash"

        await query.edit_message_text(
            "🔓 Atbash — Decode\n\n"
            "Send Atbash text to decode.\n\n"
            "Example:\n"
            "SVOOL → HELLO",
            reply_markup=reply_navigation("atbash")
        )

    elif data == "morse":
        context.user_data["mode"] = None

        await query.edit_message_text(
            "📻 Morse Code\n\nChoose an option:",
            reply_markup=morse_menu()
        )

    elif data == "morse_learn":
        context.user_data["mode"] = None

        await query.edit_message_text(
            "📻 MORSE CODE — EASY METHOD\n\n"
            "💡 Start with the simplest patterns:\n\n"
            "E = .\n"
            "T = -\n\n"
            "Then build them up:\n"
            "I = ..\n"
            "M = --\n"
            "A = .-\n"
            "N = -.\n\n"
            "3 symbols:\n"
            "S = ...\n"
            "O = ---\n\n"
            "4 symbols:\n"
            "H = ....\n\n"
            "🧠 Trick:\n"
            ". = E\n"
            "- = T\n"
            "Keep adding dots and dashes to learn the patterns.\n\n"
            "Example:\n"
            "HELLO\n"
            ".... . .-.. .-.. ---",
            reply_markup=reply_navigation("morse")
        )

    elif data == "morse_encode":
        context.user_data["mode"] = "morse_encode"

        await query.edit_message_text(
            "🔐 Morse — Encode\n\n"
            "Send text to encode.\n\n"
            "Example:\n"
            "HELLO → .... . .-.. .-.. ---",
            reply_markup=reply_navigation("morse")
        )

    elif data == "morse_decode":
        context.user_data["mode"] = "morse_decode"

        await query.edit_message_text(
            "🔓 Morse — Decode\n\n"
            "Send Morse code to decode.\n\n"
            "Example:\n"
            ".... . .-.. .-.. --- → HELLO\n\n"
            "Use / between words.",
            reply_markup=reply_navigation("morse")
        )


# =========================
# TEXT HANDLER
# =========================

async def text_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    mode = context.user_data.get("mode")

    if mode == "a1_encode":
        result = a1z26_encode(text)

        await update.message.reply_text(
            f"🔐 A1Z26\n\n"
            f"Input:\n{text}\n\n"
            f"Result:\n{result}",
            reply_markup=reply_navigation("a1z26")
        )

    elif mode == "a1_decode":
        result = a1z26_decode(text)

        await update.message.reply_text(
            f"🔓 A1Z26\n\n"
            f"Input:\n{text}\n\n"
            f"Result:\n{result}",
            reply_markup=reply_navigation("a1z26")
        )

    elif mode == "atbash":
        result = atbash(text)

        await update.message.reply_text(
            f"🪞 Atbash\n\n"
            f"Input:\n{text}\n\n"
            f"Result:\n{result}",
            reply_markup=reply_navigation("atbash")
        )

    elif mode == "morse_encode":
        result = morse_encode(text)

        await update.message.reply_text(
            f"🔐 Morse\n\n"
            f"Input:\n{text}\n\n"
            f"Result:\n{result}",
            reply_markup=reply_navigation("morse")
        )

    elif mode == "morse_decode":
        result = morse_decode(text)

        await update.message.reply_text(
            f"🔓 Morse\n\n"
            f"Input:\n{text}\n\n"
            f"Result:\n{result}",
            reply_markup=reply_navigation("morse")
        )

    else:
        await update.message.reply_text(
            "Please choose a cipher option first. 🧠",
            reply_markup=main_menu()
        )


# =========================
# MAIN
# =========================

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            text_handler
        )
    )

    print("🧠 CipherQuest is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
