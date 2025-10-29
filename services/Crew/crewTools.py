import requests
from crewai.tools import tool
from config import Config

config = Config()

# --- Wikipedia Tool ---
@tool("Wikipedia Tool")
def WikipediaTool(topic: str) -> str:
    """
    Busca informações na Wikipedia.
    """
    if not topic:
        return None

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

    try:
        response = requests.get(config.WikipediaUrl, params=params, headers={"User-Agent": "CrewAI Service/1.0"})
        data = response.json()
        page = next(iter(data["query"]["pages"].values()))
        return page.get("extract", "Nenhuma informação encontrada.")
    except Exception:
        return None

# Article Writer Tool
@tool("Article Tool")
def ArticleTool(researched_info: str, total_words: int, client):
    """
    Gera o texto inicial do artigo.
    """
    model = config.AI_MODEL
    if client is None:
        return None

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "Você é um pesquisador brasileiro profissional que escreve artigos acadêmicos claros e bem estruturados."},
            {"role": "user", "content": _get_prompt(researched_info, total_words, "escrever")}
        ],
        temperature=0.7
    )

    return response.choices[0].message.content.strip()

# Article Reviewer Tool
@tool("Review Tool")
def ReviewTool(researched_info: str, total_words: int, client):
    """
    Revisa e reescreve o artigo, entregando uma versão final aprimorada.
    """
    model = Config().AI_MODEL
    
    if client is not None:
        response = client.chat.completions.create(
            model=model if model is not None else "openrouter/auto",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Você é um revisor acadêmico profissional brasileiro. "
                        "Sua tarefa é revisar e reescrever o texto fornecido, "
                        "entregando uma nova versão do artigo completamente revisada, "
                        "fluida, natural, coerente e sem erros gramaticais. "
                        "Não explique as mudanças — apenas forneça o texto revisado final."
                    )
                },
                {
                    "role": "user",
                    "content": _get_prompt(researched_info, total_words, 'revisar e reescrever o texto final do artigo')
                }
            ],
            temperature=0.6
        )

        article_text = response.choices[0].message.content.strip()
        return article_text

    return None

# Função auxiliar de prompt
def _get_prompt(researched_info: str, words: int, action: str):
    return (
        f"Use as seguintes informações para {action} um artigo profissional "
        f"com pelo menos {words} palavras em português do Brasil:\n\n"
        f"{researched_info}\n\nArtigo:"
    )
