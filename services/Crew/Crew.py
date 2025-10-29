'''
O processo de controle do CrewAI é implementado nesta classe.
'''
from crewai import Agent, Task, Crew
from Crew.wikipediaTool import WikipediaTool
from Article import Article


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

    def generate_article(self, topic: str) -> Article:
        '''
        Executa o processo de geração de artigos usando os agentes do CrewAI
        '''
        if topic is not None:
            # Tarefa de pesquisa
            research = Task(
                description=f"Search for the topic '{topic}' on Wikipedia.",
                agent=self.researcher
            )
            
            # Tarefa de escrita
            write = Task(
                description="Use the information found on Wikipedia to write an article of at least 300 words.",
                agent=self.writer
            )

            # Estrutura das estapas de pesquisa e escrita
            crew = Crew(
                agents=[self.researcher, self.writer],
                tasks=[research, write]
            )

            # Executa as etapas de forma sequencial
            result = crew.kickoff()

            return Article(
                topic=topic,
                text=result
            )

        return Article(
            topic=None,
            text=None
        )
            