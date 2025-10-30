"""
CrewAI usando OpenAI ou OpenRouter diretamente, sem LangChain-Google.
"""

from services.crew.crewAgents import CrewAgents
from models.Article import Article
from openai import OpenAI
import os

class Crew:
    def __init__(self, controller):
        self.controller = controller

        # Configura API key e base
        os.environ["OPENAI_API_KEY"] = self.controller.config.AI_KEY
        os.environ["OPENAI_API_BASE"] = self.controller.config.AI_BASE

        # Cliente openrouter
        self.client = OpenAI(
            api_key = self.controller.config.AI_KEY,
            base_url = self.controller.config.AI_BASE
        )

        # Agentes
        self.agents = CrewAgents()

    def generate_article(self, topic: str, words: int) -> Article:
        """
        Geração de artigo em três etapas: pesquisa, escrita e revisão.
        """

        if not topic:
            return Article(topic=None, text=None)

        # Ajusta número de palavras dentro do limite
        words = words if (words and words <= self.controller.config.MAX_WORDS and words >= self.controller.config.MIN_WORDS) else self.controller.config.MIN_WORDS

        try:
            # Pesquisa
            researched_info = self.agents.researcher.tools[0].run(topic)
            if not researched_info:
                researched_info = f"Nenhuma informação encontrada para o tópico '{topic}'."

            # Escrita
            article_text = self.agents.writer.tools[0].run(
                researched_info=researched_info,
                total_words=words,
                client=self.client
            )

            # Revisão
            article_text = self.agents.reviewer.tools[0].run(
                researched_info=article_text,
                total_words=words,
                client=self.client
            )

        except Exception as e:
            article_text = f"Erro durante a geração do artigo: {e}"

        return Article(
            topic=topic,
            text=article_text
        )
