"""
Esta classe encapsula a API do wikipedia
"""
import requests
from crewai.tools import tool
from config import Config

@tool("Wikipedia Tool")
def WikipediaTool(topic: str) -> str:
    """
    Realiza a busca no Wikipedia
    """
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
        
        headers = {
            "User-Agent": "CrewAI Serice/1.0"
        }

        # Faz a requisição com o "requests"
        try:
            response = requests.get(Config().WikipediaUrl, params=params, headers=headers)
            data = response.json()
            
            # Pega a primeira página na estrutura do json: {"query": {"pages": {...}}}
            page = next(iter(data["query"]["pages"].values()))
            
            return page.get("extract", "Nenhuma informação encontrada para o tema.")
        except Exception as e:
            return None

    return None

@tool("Article Tool")
def ArticleTool(researched_info : str, total_words : int, client, model : str):
    """
    Gera um artigo com os dados obtidos
    """
    # Gera o artigo com o OpenRouter (modo automatico)
    if client is not None:
        response = client.chat.completions.create(
            model = model if model is not None else "openrouter/auto",
            messages = [
                {"role": "system", "content": "You are a helpful assistant that writes professional articles."},
                {"role": "user", "content": get_prompt(researched_info, total_words)}
            ],
            temperature = 0.7
        )
        article_text = response.choices[0].message.content.strip()

        return article_text
    
    return None

def get_prompt(researched_info : str, words : int):
        '''
        Retorna um promp dentro dos padrões do modelo utilizado
        '''
        return (
                f"Use the following information to write a professional article of at least {words} words in Brazilian Portuguese:\n\n"
                f"{researched_info}\n\nArticle:"
            )