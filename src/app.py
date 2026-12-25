"""fichier python qui contiendra servira au Flask
    recevra les actions du navigateur, appelles les méthodes des classes et transmet l'état du jeu actuel"""

# importer les méthodes et fonctions du main.py
from jeu import *
from flask import Flask, render_template, jsonify, request

# initialisation du flask
app = Flask(__name__)

game = Game(4)
joueur = game.joueurs[0]
# Route 1 : Affiche la page web au démarrage
@app.route('/')
def index():
    return render_template('main.html')

# @app.route('/nv_main', methods=['POST']) # route pour avoir un paquet visible dans le HTML
# def nv_main():
#     paquet = Paquet()
#     paquet.creer_paquet()
#     return jsonify({'donnees': [carte.nom for carte in paquet.paq]}) # réponse en langage compréhensible par le js

# route pour afficher le paquet de base
@app.route('/nv_main', methods=['POST'])
def nv_main():
    game.nouvelle_donne()
    joueur.trier()
    return jsonify({'donnees': [carte.nom for carte in joueur.main]})
"""
# route pour jouer des cartes et rafraîchir le paquet
@app.route('carte_a_jouer', methods=['POST'])
def carte_a_jouer():
    return jsonify({'valide': True, 'main_restante': [carte.nom for carte in joueur.main]})
"""
# sert à lancer le script
if __name__ == '__main__':
    app.run(debug=True)