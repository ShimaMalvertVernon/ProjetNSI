"""fichier python qui contiendra la majorité des classes
    décider de quelles cartes sont en jeu et appliquer les règles"""
## /!\ éviter de diverger les règles entre du python et du javascript, on fera l'essentiel en python

# importer les méthodes et fonctions du app.py
from app import *



class Pile:
    """classe qui regroupe les méthodes permettant la mise en marche d'une pile"""
    def __init__(self):
        self.contenu = []

    def est_vide(self):
        """méthodes qui vérifie si la pile est vide"""
        return len(self.contenu) == 0

    def empiler(self, v):
        """méthode qui ajouter une carte en haut de pile"""
        return self.contenu.append(v)

    def depiler(self):
        """méthode qui défausse la pile si elle n'est pas déjà vide"""
        if self.est_vide():
            raise IndexError()
        return self.contenu.pop()


class carte:
    """classe qui regroupe les méthodes regroupe nom, couleur, valeur et identifiant des 78 cartes"""
    def __init__(self):
        ...

class player:
    """classe qui regroupe les méthodes permettant de representer la main du joueur"""
    def __init__(self):
        ...

class paquet:
    """classe qui regroupe les méthodes permettant de construire, mélanger, couper, distribuer le paquet"""
    def __init__(self):
        ...

class Game:
    """classe qui regroupe les méthodes permettant de mettre en place la partie en général et coordonne les actions"""
    def __init__(self):
        ...

