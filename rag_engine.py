# MUDANÇA AQUI: Imports do Google
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
import config
import os

class FinanceBotBrain:
    def __init__(self):
        if not os.path.exists(config.VECTOR_DB_PATH):
            raise FileNotFoundError("Índice não encontrado. Rode o indexador.py novamente!")

        # 1. Configura Embeddings do Google
        self.embeddings = GoogleGenerativeAIEmbeddings(
            model="models/embedding-001",
            google_api_key=config.GOOGLE_API_KEY
        )
        
        # 2. Carrega o Banco Vetorial
        self.vectorstore = FAISS.load_local(
            config.VECTOR_DB_PATH, 
            self.embeddings, 
            allow_dangerous_deserialization=True
        )
        
        # 3. Configura o LLM (Gemini)
        self.llm = ChatGoogleGenerativeAI(
            model=config.MODEL_NAME, 
            temperature=config.TEMPERATURE,
            google_api_key=config.GOOGLE_API_KEY,
            convert_system_message_to_human=True # Necessário em versões antigas do langchain, ajuda na compatibilidade
        )

        self.PROMPT = PromptTemplate(
            template=config.SYSTEM_PROMPT, 
            input_variables=["context", "question"]
        )

        self.qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=self.vectorstore.as_retriever(search_kwargs={"k": 4}),
            chain_type_kwargs={"prompt": self.PROMPT}
        )

    def perguntar(self, query):
        try:
            resposta = self.qa_chain.invoke({"query": query})
            return resposta['result']
        except Exception as e:
            return f"Erro ao processar com Gemini: {str(e)}"