"""
Esta classe encapsula a API do wikipedia
"""
import requests
from crewai_tools import BaseTool
from config import Config

class WikipediaTool(BaseTool):
    name = "Wikipedia Tool"
    descripton = "Search Wikipedia for information on a specific topic."

    def _run(self, topic : str) -> str:
        if topic is not None:
            # Os parametros de pesquisa na API. 
            params = {
                "action": "query",
                "prop": "extracts",
                "explaintext": 1,
                "titles": topic,
                "exlimit": 1,
                "format": "json",
                "utf8": 1,
                "redirects": 1
            }

            # Faz a requisição com o "requests"
            try:
                response = requests.get(Config().WikipediaUrl, params=params)
                data = response.json()
                
                # Pega a primeira página na estrutura do json: {"query": {"pages": {...}}}
                page = next(iter(data["query"]["pages"].values()))
                
                return page.get("extract", "Nenhuma informação encontrada para o tema.")
            except Exception as e:
                return f"Error: {e}"

        return "Topic is invalid!"