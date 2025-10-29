'''
O processo de controle do CrewAI é implementado nesta classe.
'''
from crewai import Agent, Task, Crew
from pydantic import BaseModel
from wikipediaTool import WikipediaTool


class Crew:
    def __init__(self):
        # Agente de pesquisa
        self.researcher = Agent(
            role="Wikipedia researcher",
            goal="To find relevant information about a topic on Wikipedia.",
            backstory="You are a researcher who gathers accurate and relevant information on a given topic to help writers."
        )
        # Agente de escrita
        self.writer = Agent(
            role="Article writer",
            goal="Create professional and well-structured articles based on researched information.",
            backstory="You are an experienced article writer, capable of transforming data into professional scientific texts."
        )

        # Ferramenta de pesquisa implementada na classe WikipediaTool
        self.researcher.tools = [WikipediaTool()]

    