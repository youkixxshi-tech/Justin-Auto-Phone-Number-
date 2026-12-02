import os
import re
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, ContextTypes, filters

BOT_TOKEN = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")

PAYMENT_NUMBER = "09799065378"
PAYMENT_NAME = "Hein Min Htet"

KPAY_REPLY = (
    "💳 **KBZPay**\n"
    f"Phone: `{PAYMENT_NUMBER}`\n"
    f"Name: **{PAYMENT_NAME}**"
)

WAVE_REPLY = (
    "🌊 **WavePay**\n"
    f"Phone: `{PAYMENT_NUMBER}`\n"
    f"Name: **{PAYMENT_NAME}**"
)

BOTH_REPLY = (
    "💳 **KBZPay & WavePay**\n"
    f"Phone: `{PAYMENT_NUMBER}`\n"
    f"Name: **{PAYMENT_NAME}**"
)


async def start_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Bot Ready! 'kpay', 'wave', ဒါမှမဟုတ် 'ဖုန်းနံပါတ်' လို့ ရေးပြီး စမ်းကြည့်ပါ။"
    )


async def auto_payment_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    text = update.message.text.lower().strip()

    # ဖုန်းနံပါတ် / number မေးခွန်းများ (KPay + Wave နှစ်ခုလုံး ပြန်ပေးမည်)
    phone_keywords = ["ဖုန်းနံပါတ်", "ဖုန်း နံပါတ်", "phone", "number", "num", "နံပါတ်"]
    has_kpay = bool(re.search(r"\bkpay\b|\bkbz\b|ကေပေး|ကေဘီဇက်", text))
    has_wave = bool(re.search(r"\bwave\b|ဝေ့ဗ်|ဝေ့|ဝေ", text))
    has_phone = any(k in text for k in phone_keywords)

    # KPay နဲ့ Wave နှစ်ခုလုံး ပါရင် ဖြစ်စေ၊ ဖုန်းနံပါတ်လို့ သီးသန့် မေးရင် ဖြစ်စေ နှစ်ခုလုံး ပြန်မယ်
    if (has_kpay and has_wave) or (has_phone and not has_kpay and not has_wave):
        await update.message.reply_text(BOTH_REPLY, parse_mode="Markdown")
    elif has_kpay:
        await update.message.reply_text(KPAY_REPLY, parse_mode="Markdown")
    elif has_wave:
        await update.message.reply_text(WAVE_REPLY, parse_mode="Markdown")


def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start_cmd))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, auto_payment_reply))
    print("Payment Info Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
