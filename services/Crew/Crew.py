"""
CrewAI usando ChatGPT (OpenAI) diretamente, sem LangChain-Google.
"""

from crewai import Agent, Task, Crew as CrewBase
from services.crew.tools import WikipediaTool, ArticleTool
from services.crew.Article import Article
from openai import OpenAI
import os

class Crew:
    def __init__(self, controller):
        self.controller = controller

        os.environ["OPENAI_API_KEY"] = self.controller.config.AI_KEY
        os.environ["OPENAI_API_BASE"] = self.controller.config.AI_BASE

        self.client = OpenAI(
            base_url=self.controller.config.AI_BASE,
            api_key=self.controller.config.AI_KEY
        )

        # Agente de pesquisa
        self.researcher = Agent(
            role="Wikipedia researcher",
            goal="Find relevant information about a topic on Wikipedia.",
            backstory="You are a researcher who gathers accurate and relevant information on a given topic to help writers.",
            tools=[WikipediaTool],
            llm=None 
        )

        # Agente de escrita
        self.writer = Agent(
            role="Article writer",
            goal="Create professional and well-structured articles based on researched information.",
            backstory="You are an experienced article writer, capable of transforming data into professional scientific texts.",
            tools=[ArticleTool],
            llm=None
        )

    def generate_article(self, topic : str, words : int) -> Article:
        """
        Executa o processo de geração de artigos usando os agentes do CrewAI
        """
        # Tópico inválido
        if not topic:
            return Article(topic=None, text=None)
        
        # Verificação do número de palavras
        words = words if (words and words <= self.controller.config.MAX_WORDS and words >= self.controller.config.MIN_WORDS) else self.controller.config.MIN_WORDS

        # Tarefa de pesquisa no Wikipedia
        research_task = Task(
            description=f"Search for the topic '{topic}' on Wikipedia.",
            expected_output="Text containing relevant information about the researched topic.",
            agent=self.researcher
        )

        # Tarefa de escrita do artigo
        write_task = Task(
            description=f"Create a article with researched info.",
            expected_output="Professional article with researched informations.",
            agent=self.writer,
        )

        # Tenta executar o processo de pesquisa e escrita em sequência
        try:
            # Executa a task de busca com no Wikipedia
            researched_info = research_task.agent.tools[0].run(topic)
            
            # Executa a task de escrita do artigo
            article_text = write_task.agent.tools[0].run(
                researched_info=researched_info,
                total_words=words,
                client=self.client,
                model=self.controller.config.AI_MODEL
            )
        except Exception as e:
            article_text = f"Error: {e}"

        # Se houver erro, retorna o mesmo no text do artigo
        return Article(
            topic=topic,
            text=article_text
        )

    