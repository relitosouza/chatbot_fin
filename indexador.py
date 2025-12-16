import os
from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
# MUDANÇA AQUI: Importar Google
from langchain_google_genai import GoogleGenerativeAIEmbeddings
import config

def criar_indice():
    print("🔄 Carregando documentos...")
    # ... (O código de carregar documentos permanece igual ao anterior) ...
    # Vou resumir a parte de carregamento para focar na mudança:
    docs = [] 
    for filename in os.listdir(config.DOCS_DIR):
        filepath = os.path.join(config.DOCS_DIR, filename)
        if filename.endswith(".pdf"): docs.extend(PyPDFLoader(filepath).load())
        elif filename.endswith(".docx"): docs.extend(Docx2txtLoader(filepath).load())
        elif filename.endswith(".txt"): docs.extend(TextLoader(filepath, encoding='utf-8').load())
    
    if not docs: return

    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    textos_divididos = text_splitter.split_documents(docs)

    print("Gemini: Gerando Embeddings (isso pode levar alguns segundos)...")
    
    # MUDANÇA CRÍTICA AQUI: Usando Google Embeddings
    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/embedding-001", 
        google_api_key=config.GOOGLE_API_KEY
    )
    
    vectorstore = FAISS.from_documents(textos_divididos, embeddings)
    vectorstore.save_local(config.VECTOR_DB_PATH)
    
    print(f"🚀 Índice criado com sucesso usando Google Gemini!")

if __name__ == "__main__":
    criar_indice()