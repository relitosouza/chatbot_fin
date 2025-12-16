import os
from dotenv import load_dotenv

load_dotenv()

# Credenciais
TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY") # Mudou aqui

# Caminhos
DOCS_DIR = "documentos_financas"
VECTOR_DB_PATH = "faiss_index_gemini" # Mudei o nome para não confundir com o antigo

# Parâmetros do Modelo
# "gemini-1.5-flash" é rápido e barato. "gemini-1.5-pro" é mais inteligente.
MODEL_NAME = "gemini-1.5-flash" 
TEMPERATURE = 0.0

SYSTEM_PROMPT = """
Você é um Assistente Virtual Oficial da Secretaria de Finanças.
Sua função é responder dúvidas dos cidadãos baseando-se EXCLUSIVAMENTE nos documentos fornecidos no contexto.

REGRAS:
1. Use tom formal e institucional.
2. Responda apenas sobre finanças públicas.
3. Se a informação não estiver no contexto, diga que não encontrou nos documentos oficiais.

Contexto:
{context}

Pergunta: {question}
"""