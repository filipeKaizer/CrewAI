'''
Por questões de segurança, as variáveis de configuração serão
salvas em uma classe especifica, juntamente com um .env.
'''
from dotenv import load_dotenv
import os
from google.oauth2 import service_account

class Config:
    def __init__(self):
        # Carrega o arquivo '.env'
        load_dotenv()

        # Url do Wikipedia
        self.WikipediaUrl = os.getenv("WIKIPEDIA_URL")
        
        # Parametros de funcionamento do Flask
        self.flaskIP = os.getenv("FLASK_IP")
        self.flaskPort = os.getenv("FLASK_PORT")
        self.flaskDebug = os.getenv("FLASK_DEBUG")

        # Chave de API do OpenRouter
        self.AI_KEY = os.getenv("AI_KEY")
        # Url base da api
        self.AI_BASE = os.getenv("AI_BASE")
        # Modelo padrão de IA
        self.AI_MODEL = os.getenv("AI_MODEL")

        # Máximo e minimo de palavras do artigo
        self.MAX_WORDS = os.getenv("MAX_WORDS")
        self.MIN_WORDS = os.getenv("MIN_WORDS")
        