import asyncio
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from agent_core import get_new_opportunities
from config import BOT_TOKEN, CHECK_INTERVAL

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hi! I fetch jobs, gigs, crypto projects, and web3 opportunities automatically.\n"
        "You'll get updates every 5 minutes.\n"
        "Type /projects to see current opportunities."
    )

async def projects(update: Update, context: ContextTypes.DEFAULT_TYPE):
    opportunities = await get_new_opportunities()
    if not opportunities:
        reply = "No new opportunities found."
    else:
        reply = "\n\n".join(opportunities)
    await update.message.reply_text(reply)

async def monitor_opportunities(app):
    while True:
        try:
            new_ops = await get_new_opportunities()
            if new_ops:
                message = "🚀 New Opportunities Found:\n\n" + "\n\n".join(new_ops)
                # Replace YOUR_TELEGRAM_USER_ID with your Telegram user ID
                await app.bot.send_message(chat_id=7584290815, text=message)
        except Exception as e:
            print("Error in monitoring:", e)
        await asyncio.sleep(CHECK_INTERVAL)

async def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("projects", projects))
    # Start background monitoring
    asyncio.create_task(monitor_opportunities(app))
    await app.run_polling()

if _name_ == "_main_":
    asyncio.run(main())