# 🧠 Article Generator

Sistema multiagentes utilizando **CrewAI** para geração automática de artigos científicos com o auxílio em informações obtidas da Wikipedia e modelos de linguagem hospedados no **OpenRouter**.

**Autor:** Filipe Sacchet Kaizer  

---

## 🚀 Clonando o projeto

Para trabalhar com os arquivos deste projeto, primeiro realize a clonagem do repositório no seu ambiente de desenvolvimento por meio do comando abaixo:

~~~bash
git clone https://github.com/filipeKaizer/CrewAI.git
~~~

Saída esperada:

~~~bash
Cloning into 'CrewAI'...
remote: Enumerating objects: 38, done.
remote: Counting objects: 100% (38/38), done.
remote: Compressing objects: 100% (32/32), done.
remote: Total 38 (delta 10), reused 29 (delta 4), pack-reused 0 (from 0)
Receiving objects: 100% (38/38), 10.02 KiB | 539.00 KiB/s, done.
Resolving deltas: 100% (10/10), done.
~~~

Para confirmar que o repositório foi clonado corretamente, liste os diretórios disponíveis com o comando `dir` (Windows) ou `ls` (Linux/macOS).  
Você deverá visualizar a pasta **CrewAI**, entre outras:

~~~bash
Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
d-----        29/10/2025     15:26                CrewAI <- Repositório de interesse
d-----        12/09/2025     12:52                Códigos
...
~~~

---

## 📂 Acessando o projeto

Entre no diretório do projeto:

~~~bash
cd CrewAI
~~~

---

## 📦 Instalando dependências

As dependências do projeto estão listadas no arquivo `requirements.txt`.  
Existem duas formas de instalar e executar este projeto: com ou sem ambiente virtual Python.

### ✅ Com ambiente virtual (recomendado)

1. Crie o ambiente virtual:

~~~bash
python -m venv virtual_env
~~~

2. Ative o ambiente virtual:

* **Linux / macOS:**
~~~bash
source virtual_env/bin/activate
~~~ 

* **Windows:**
~~~bash
virtual_env\Scripts\activate
~~~ 

3. Instale as dependências:

~~~bash
pip install -r requirements.txt
~~~

4. Para sair do ambiente virtual:

~~~bash
deactivate
~~~

---

### ⚙️ Sem ambiente virtual

1. Instale globalmente as dependências:

~~~bash
pip install -r requirements.txt
~~~

---

## 🔧 Configurando o projeto

O arquivo `config.py` carrega variáveis de ambiente do arquivo **.env**, responsável pelas configurações de API e Flask.  
Por motivos de segurança, o `.env` não é compartilhado neste repositório.  
Crie-o manualmente seguindo o exemplo abaixo:

~~~env
WIKIPEDIA_URL="https://pt.wikipedia.org/w/api.php"

FLASK_IP="0.0.0.0"
FLASK_PORT=5000
FLASK_DEBUG=False

AI_KEY="api_openrouter_aqui"
AI_BASE="https://openrouter.ai/api/v1"
AI_MODEL="nvidia/nemotron-nano-12b-v2-vl:free"

MAX_WORDS=1000
MIN_WORDS=300
~~~

**Descrição das variáveis:**

| Variável | Descrição |
|-----------|------------|
| `WIKIPEDIA_URL` | URL da API da Wikipedia — **não alterar** |
| `FLASK_IP` | IP permitido pelo serviço Flask — **mantenha 0.0.0.0** |
| `FLASK_PORT` | Porta usada pelo serviço Flask — **5000 por padrão** |
| `FLASK_DEBUG` | Ativa o modo debug do Flask — **mantenha False em produção** |
| `AI_KEY` | Chave de acesso à API do OpenRouter — obtenha em [openrouter.ai/settings/keys](https://openrouter.ai/settings/keys) |
| `AI_BASE` | Endpoint da API do OpenRouter — **não alterar** |
| `AI_MODEL` | Modelo padrão de IA — consulte opções em [openrouter.ai/models](https://openrouter.ai/models) |
| `MAX_WORDS` | Número máximo de palavras por artigo |
| `MIN_WORDS` | Número mínimo de palavras por artigo |

---

## ▶️ Executando o projeto

Após criar o arquivo `.env`, execute o sistema com o comando abaixo dentro do diretório do projeto:

~~~bash
python3 controller.py
~~~

---

## 🌐 Utilizando o sistema

Após iniciar o projeto, o Flask expõe as rotas configuradas em `Flask_service`.  
Por padrão, o serviço roda em `http://127.0.0.1:5000`.

### Endpoints principais

- **Gerar artigo:**  
  `GET /article?topic=Futebol` (http://127.0.0.1?topic=Futebol)  
  Exemplo de resposta:
  ~~~json
  {
      "article": "O Futebol é um dos esportes mais populares do mundo...",
      "topic": "Futebol"
  }
  ~~~

- **Verificar status:**  
  `GET /status`  
  Retorna o estado atual do serviço.

### Teste via cURL:

~~~bash
curl -X curl -X GET "http://127.0.0.1:5000/article?topic=Futebol"
~~~

### Saída esperada
Se a sua requisição ocorrer corretamente, o resultado deverá ser parecido com o mostrado a seguir:

~~~bash
{
  "article": "**O Futebol: Um Fen\u00f4meno Cultural e Esportivo Global**  \n\nO futebol, conhecido [...]",
  "topic": "Futebol"
}
~~~

---

## ⚙️ Funcionamento interno

O **Article Generator** utiliza o paradigma de **multiagentes** do **CrewAI**, onde cada agente é responsável por uma etapa do processo de criação do artigo.

### 🔁 Fluxo de execução

1. **Flask** recebe a requisição de geração.
2. **Researcher Agent** (pesquisador) busca informações na Wikipedia via `WikipediaTool`.
3. **Writer Agent** (escritor) cria o artigo base com base nos dados pesquisados.
4. **Reviewer Agent** (revisor) revisa e reescreve o texto, gerando a versão final refinada.
5. O artigo revisado é retornado ao cliente pela API Flask.

Cada agente utiliza ferramentas específicas (`tools`) que encapsulam o acesso a APIs externas, prompts e modelos.

---

## 🧩 Estrutura do projeto

~~~bash
CrewAI/
│
├── controller.py                   # Ponto de entrada principal do sistema
├── config.py                       # Configurações e variáveis de ambiente
├── requirements.txt                # Dependências do projeto
│
├── models/
│   └── Article.py                  # Modelo de dados do artigo
│
└── services/
    ├── Flask_service/              # Rotas e inicialização do Flask
    │   └── __init__.py
    │
    └── crew/                       # Módulos relacionados ao CrewAI
        ├── Crew.py                 # Classe principal que orquestra os agentes
        ├── crewAgents.py           # Definição dos agentes (Researcher, Writer, Reviewer)
        └── crewTools.py            # Ferramentas usadas pelos agentes (Wikipedia, Article, Review)
~~~

---

## 🧠 Principais componentes
O projeto foi desenvolvido baseando-se na arquitetura MVC, sendo portanto separado em serviços (`CrewAI`), visualização (`Flask`) e controle (`controller`). Abaixo são explicados os componentes desta estrutura:

### `controller.py`
É o ***coração*** do sistema, sendo responsável por instancias os serviços `Flask` e `Crew`. 

### `services/Flask_service.py`
Encapsula as rotas do Flask, sendo posteriormente importadas no controller. Até o momento, é definida apenas uma rota:
- **/article**: recebe um tópico definido pelo usuário e realiza a chamada do objeto principal do serviço CrewAI (`Crew`). Por padrão, possuí dois parâmetros de entrada:
    * `topic` (**obrigatório**): tópico escolhido pelo usuário. Ex.: Futebol.
    * `words` (**opcional**): número minímo de palavras do artigo.  

### `services/crew/Crew.py`
Gerencia o pipeline completo: cria os agentes, executa as etapas de pesquisa, escrita e revisão, e retorna o artigo final como um objeto `Article`.

### `services/crew/crewAgents.py`
Define três agentes:
- **Researcher:** busca e coleta dados.
- **Writer:** gera o texto inicial.
- **Reviewer:** revisa e reescreve o artigo final.

### `services/crew/crewTools.py`
Contém as ferramentas:
- **WikipediaTool** — busca conteúdo diretamente da API do Wikipedia.  
- **ArticleTool** — usa o modelo OpenRouter para redigir o texto inicial.  
- **ReviewTool** — revisa e reescreve o texto, entregando a versão final aprimorada.

### `models/Article.py`
Contém a estrutura base doas artigos gerados
- **topic** — tópico utilizado na geração do artigo
- **article** — artigo gerado

### `config.py`
Contém as veriaveis globais do sistema, como:
- **WikipediaUrl** — armazena a url da API do Wikipedia
- **flaskIP** — range de endereços permitidos no serviço Flask
- **flaskPort** — porta utilizada pelo dispositivo para acessar o serviço flask
- **AI_KEY** — chave de API do OpenRouter
- **AI_BASE** — endereço de IP base usado pelo OpenRouter
- **AI_MODEL** — modelo de IA utilizado para as predições
- **MAX_WORDS** — Número máximo de palavras de um artigo
- **MIN_WORDS** — Número minímo de palavras de um artigo
---