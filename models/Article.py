"""
Estrutura do artigo utilizando o pydantic
"""
from pydantic import BaseModel

class Article(BaseModel):
    topic: str
    text: str