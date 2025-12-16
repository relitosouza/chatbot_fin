import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters
from rag_engine import FinanceBotBrain
import config

# Configuração de Logs
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# Inicializa o Cérebro da IA
try:
    bot_brain = FinanceBotBrain()
    print("🧠 Cérebro da IA carregado com sucesso!")
except Exception as e:
    print(f"❌ Erro crítico ao carregar IA: {e}")
    exit(1)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg_boas_vindas = (
        "🏛️ **Olá! Sou o Assistente Virtual da Secretaria de Finanças.**\n\n"
        "Estou aqui para tirar dúvidas sobre IPTU, ISS, Taxas e Processos Administrativos.\n"
        "Todas as minhas respostas são baseadas nos documentos oficiais.\n\n"
        "Como posso ajudar você hoje?"
    )
    await update.message.reply_text(msg_boas_vindas, parse_mode='Markdown')

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_msg = update.message.text
    user_id = update.effective_user.id
    
    print(f"📩 Mensagem de {user_id}: {user_msg}")
    
    # Envia ação de "digitando..." para melhorar a UX
    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action='typing')
    
    # Processa a resposta
    resposta = bot_brain.perguntar(user_msg)
    
    await update.message.reply_text(resposta)

if __name__ == '__main__':
    if not config.TELEGRAM_TOKEN:
        print("❌ Erro: Token do Telegram não encontrado no .env")
        exit(1)

    application = ApplicationBuilder().token(config.TELEGRAM_TOKEN).build()
    
    start_handler = CommandHandler('start', start)
    msg_handler = MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message)
    
    application.add_handler(start_handler)
    application.add_handler(msg_handler)
    
    print("🤖 Bot da Secretaria de Finanças está ONLINE...")
    application.run_polling()