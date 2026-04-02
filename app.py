from flask import Flask

app = Flask (__name__)

@app.route('/')
def home():
    return "Site de categorias de jogos"

@app.route('/jogododia') #Camelcase #jogo_do_dia Snake Case 🐍
def game():
    return "God of War⚔️, recomendacão do Nicollas"

@app.route('/jogodeluta')
def luta():
    return "Streat fighter🥊, recomendacão do Murilo"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
