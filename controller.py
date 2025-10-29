"""
O sistema foi desenvolvido baseando-se na arquitetura MVC. 
Essa classe representa o controller da arquitetura
"""
from config import Config
from flask import Flask
from services.Flask_service import FlaskService
from services.crew.Crew import Crew

class Controller:
    def __init__(self, config : Config):
        # Arquivo de configuração global
        self.config = config

        # Serviço Flask
        self.flask = Flask(__name__)

        # Serviço do CrewAI
        self.Crew = Crew(self)

        # Rotas do flask
        FlaskService(self)

# É usado apenas uma única instância do config
config = Config()

# Execução
controller = Controller(config)
app = controller.flask

if __name__ == "__main__":
    app.run(host=config.flaskIP, port=config.flaskPort, debug=config.flaskDebug)