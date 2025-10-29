"""
Essa classe representa a View da arquitetura MVC. 
A biblioteca escolhida foi Flask
"""

from flask import request, jsonify

class FlaskService:
    def __init__(self, controller):

        # Rota para usar o serviço de geração de artigos
        @controller.flask.route('/article', methods=["GET", "POST"])
        def articleRoute():
            try:
                topic = request.args.get('topic', type=str)
                words = request.args.get('words', type=int)

                article = controller.Crew.generate_article(topic=topic, words=words)
                
                return jsonify({
                    'topic': article.topic,
                    'article': article.text
                }), 200
            except Exception as e:
                return jsonify({"status": f"{e}"}), 401
            
