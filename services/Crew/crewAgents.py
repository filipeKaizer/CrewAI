from crewai import Agent
from services.crew.crewTools import WikipediaTool, ArticleTool, ReviewTool
import os
from openai import OpenAI

class CrewAgents:
    def __init__(self):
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

        self.reviewer = Agent(
            role="Article reviewer",
            goal="Review the obtained article, correcting any possible spelling errors.",
            backstory="You are an experienced article reviewer, responsible for correcting articles and ensuring their suitability for journal publications.",
            tools=[ReviewTool],
            llm=None
        )