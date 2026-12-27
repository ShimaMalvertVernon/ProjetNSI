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


@app.route('/nv_main', methods=['POST'])
def nv_main():
    game.nouvelle_donne()
    joueur.trier()
    return jsonify({'donnees': game.main_du_joueur(1)})

# route pour jouer des cartes et rafraîchir le paquet
@app.route('/carte_a_jouer', methods=['POST'])
def carte_a_jouer():
    donnees = request.get_json() or {} # c'est la syntaxe pour récupérer ce qui est envoyé par le js
    identifiant = donnees.get('identifiant') # on crée une variable qui contient ce qu'a envoyé le js
    # la différence avec donnees, c'est surtout dans un cas où le js envoie plusieurs choses et qu'il faudrait les séparer

    joueur_humain = 0 
    if game.joueur_actif != joueur_humain:
        return jsonify({'valide': False}) # si ce n'est pas au tour du joueur on renvoie False
     
    if game.carte_au_pli(0, identifiant):
        return jsonify({'valide': True, 'main_restante': [carte.nom for carte in joueur.main]}) # on renvoie le paquet sans la carte posée (on l'actualise)
    return jsonify({'valide': False}) # si la carte n'est pas bonne, on le dit quand même pour que le js puisse continuer

# sert à lancer le script
if __name__ == '__main__':
    app.run(debug=True)