"""fichier python qui contiendra servira au Flask
    recevra les actions du navigateur, appelles les méthodes des classes et transmet l'état du jeu actuel"""

# importer les méthodes et fonctions du main.py
from main import *
from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

# Route 1 : Affiche la page web au démarrage
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/nv_main') # route pour avoir un paquet visible dans le HTML
def nv_main():
    paquet = 'nom de la fonction python qui crée le paquet'
    return jsonify({'donnees': str(paquet)}) # réponse en langage compréhensible par le js, le paquet doit être une chaine de caractère
