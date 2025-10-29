'''
Por questões de segurança, as variáveis de configuração serão
salvas em uma classe especifica, juntamente com um .env.
'''
from dotenv import load_dotenv
import os

class Config:
    def __init__(self):
        # Carrega o arquivo '.env'
        load_dotenv()

        self.WikipediaUrl = os.getenv("WIKIPEDIA_URL")