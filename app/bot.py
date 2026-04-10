import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

if not TOKEN:
    raise ValueError("Token não encontrado! Verifique o arquivo .env e a variável TELEGRAM_BOT_TOKEN.")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Olá! 👋\n\nSeu bot OpenClaw (opc) está funcionando no Telegram com sucesso!"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Comandos disponíveis:\n"
        "/start - Inicia o bot\n"
        "/help - Mostra esta ajuda"
    )

async def post_init(application: Application):
    print("Removendo webhook antigo (se existir)...")
    await application.bot.delete_webhook(drop_pending_updates=True)

def main():
    print("Bot iniciando...")

    app = (
        Application.builder()
        .token(TOKEN)
        .post_init(post_init)
        .build()
    )

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))

    print("Bot em execução. Pressione CTRL + C para parar.")
    app.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()
