`Autor: Filipe Sacchet Kaizer`

# Article Generator
Sistema multiagentes utilizando o CrewAI para geração de artigos.

## 🚀 Clonando o projeto

Para trabalhar com os arquivos deste projeto, primeiro realize a clonagem do repositório no seu ambiente de desenvolvimento por meio do comando abaixo:

~~~bash
git clone https://github.com/filipeKaizer/CrewAI.git
~~~

Saída esperada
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
Você deverá visualizar a pasta CrewAI, entre outras:

~~~bash
Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
d-----        29/10/2025     15:26                CrewAI
d-----        12/09/2025     12:52                Códigos
...
~~~

## Acessando o projeto

Entre no diretório do projeto

~~~bash
cd CrewAI
~~~

## 📦 Instalando dependências

As dependências do projeto estão listadas no arquivo `requirements.txt`. Existem duas formas de instalar e executar este projeto: através do ambiente virtual python (mais seguro e recomendado) ou sem ambiente virtual. O processo de instalação é apresentado para ambos os métodos:

### Com ambiente virtual

1. Crie o ambiente virtual

~~~bash
python -m venv virtual_env
~~~

2. Entre no ambiente virtal

* **Linux**:
~~~bash
source virtual_env/bin/activate
~~~ 

* **Windows**:
~~~bash
virtual_env\Scripts\activate
~~~ 

3. Instale as dependências
~~~bash
pip install -r requirements.txt
~~~

5. Para sair do ambiente virtual
~~~bash
deactivate
~~~

### Sem ambiente virtual

1. Instale globalmente as dependências
~~~bash
pip install -r requirements.txt
~~~

## Configure o projeto

Na classe `Config` existe um conjunto de variáveis para o correto funcionamento do projeto. Estas variáveis são carregadas de um arquivo **.env** que, por questões de segurança, não é compartilhado neste repositório. Entretanto, o mesmo pode ser criado seguindo a estrutura abaixo:

~~~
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

Onde:

- `WIKIPEDIA_URL`: é o Url de acesso à API do Wilipedia - **não precisa alterar**;
- `FLASK_IP`: é o range de ips permitidos no serviço Flask - **mantenha 0.0.0.0 para aceitar todas as requisições**;
- `FLASK_PORT`: é a porta usada para acessar o serviço na máquina local - **Não precisa alterar**;
- `FLASK_DEBUG`: ativa ou desativa o modo de debug do Flask - **Por questões de segurança, mantenha desativado (False)**;
- `AI_KEY`: chave da API do openrouter - **Altere para uma chave verdadeira, gerada no site *https://openrouter.ai/settings/keys***;
- `AI_BASE`: site base para o acesso aos modelos - **Não precisa alterar**;
- `AI_MODEL`: modelo padrão utilizado para gerar os artigos - **Outro modelo podem ser encontrados em *https://openrouter.ai/models***;
- `MAX_WORDS`: número máximo permitido de palavras para um artigo - **Usado quando um número de palavras não é informado**;
- `MIN_WORDS`: número minimo permitido de palavras - **Mesmo valor definido na descrição do desafio**.

## Executando o projeto

Uma vez criado o arquivo de variáveis `.env`, execute o comando abaixo dentro do diretório do projeto (com ou sem o ambiente virtual):

~~~bash
python3 controller.py
~~~

## Utilizando o sistema

Após iniciar o projeto (`python3 controller.py`), o sistema expõe as rotas definidas em `Flask_service`. Existem dois modos principais de uso:

- Interface HTTP (Flask)
    - Por padrão, o serviço Flask roda em `http://127.0.0.1:5000`.
    - Endpoint principal (exemplo):
        - `No navegador: 127.0.0.1:5000/article?topic=Futebol` — Gera um artigo sobre Futebol. Body JSON esperado:
            ~~~json
            {
                "article": "O Futebol: O Esporte...", <- Pelo menos 300 palavras
                "topic": "Futebol"
            }
            ~~~
        - `GET /status` — Retorna status do serviço.
    - Para testar localmente:
        ~~~bash
        curl -X POST http://127.0.0.1:5000/generate_article \
            -H "Content-Type: application/json" \
            -d '{"title":"AI no Brasil","keywords":["IA","automação"],"length":"medium"}'
        ~~~

Observação: ajuste as variáveis de ambiente em `.env` (por exemplo portas, chaves de API ou diretórios) conforme seu ambiente. 

## ⚙️ Funcionamento

O sistema utiliza múltiplos agentes (Crew) que colaboram para gerar o conteúdo do artigo. Cada agente possui funções específicas (pesquisa e escrita) e comunica-se por meio de ferramentas definidas em `services/crew/tools.py`. O fluxo básico é:

1. `Flask`: Recebe requisição de geração (via API ou CLI).
2. `Researcher`: Agente pesquisa fontes e coleta contexto.
3. `Writer`: Agente de escrita monta rascunho com base em prompts e ferramentas.
4. `Reviewer`: Agente de revisão aplica correções e validações.
5. `Flask`: Retorna o resultado ao usuário.

### 📁 Estrutura do projeto

~~~bash
CrewAI/
│
├── controller.py          # Ponto de entrada do sistema
├── config.py              # Contém as variáveis do sistema
├── requirements.txt       # Dependências do projeto
└── services/              # Serviços externos 
        ├── Flask_service      # Encapsula as rotas do Flask
        └── crew/              # Arquivo do CrewAI
                ├── Article.py     # Classe do Artigo
                ├── Crew.py        # Serviço Crew
                └── tools.py       # Tools usadas pelos agentes do Crew 
~~~

### Fluxo de execução

- Iniciar serviço: `python3 controller.py`
- Receber requisição -> Disparar pipeline de agentes -> Gerar e revisar artigo -> Entregar resultado
- Logs são gravados no console e, se configurado, em arquivo (`logging` configurável em `config.py`).
