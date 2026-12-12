"""fichier python qui contiendra la majorité des classes
    décider de quelles cartes sont en jeu et appliquer les règles"""
## /!\ éviter de diverger les règles entre du python et du javascript, on fera l'essentiel en python
import random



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

class Carte:
    """classe qui regroupe les méthodes regroupe nom, couleur, valeur et identifiant des 78 cartes"""
    def __init__(self, n, c, v, p, id, b):
        self.nom = n
        self.couleur = c
        self.valeur = v
        self.poids = p
        self.identifiant = id
        self.bout = b

class Player:
    """classe qui regroupe les méthodes permettant de representer la main du joueur"""
    def __init__(self, n):
        self.main = []
        self.nom = n

    def recevoir(self, carte):
        self.main.append(carte)

    def jouer(self, identifiant):
        for i, carte in enumerate(self.main):
            if carte.identifiant == identifiant: #.identifiant est une instance de la classe Carte
                return self.main.pop(i)
        raise ValueError

    ## autre méthode autre que enumerate
    # def jouer(self, identifiant):
    #     for i in range(len(self.main)):
    #         if self.main[i].id == identifiant:
    #             return self.main.pop(i)


class Paquet:
    """classe qui regroupe les méthodes permettant de construire, mélanger, couper, distribuer le paquet"""
    def __init__(self):
        # initialisation d'un tableau vide dans lequel on va définir le paquet avec des objet de la classe Carte
        self.paq = []

    def creer_paquet(self):
        # fonction qui remplie le tableau
        for nbr, couleur in {1: 'Coeur', 2: 'Pique', 3: 'Trêfle', 4: 'Carreau'}.items():
            # si la carte est une couleur on fait une itération pour définir sa valeur et sa couleur avec les autres attributs
            for valeur, nom in {1: '1' , 2: '2', 3: '3', 4: '4', 5: '5', 6: '6', 7: '7', 8: '8', 9: '9', 10: '10', 11: 'Valet', 12: 'Cavalier', 13: 'Dame', 14: 'Roi'}.items():
                self.paq.append(Carte(" " + nom + ' de ' + couleur, couleur, max(0.5, valeur - 9.5), valeur, nbr * 14 - 14 + valeur, False))
        for k in range(1, 22):
            # si c'est un atout, sa couleur est 'atout', sa valeur est comme une carte classique (sauf les bouts) mais leur poids change 
            if k == 1 or k == 21:
                self.paq.append(Carte(" " + str(k) + " d'atout", 'atout', 4.5, 100 + k, 56 + k, True))
            else:
                self.paq.append(Carte(str(k) + " d'atout", 'atout', 0.5, 100 + k, 56 + k, False))
        # l'excuse est une carte unique donc définit sans itération
        self.paq.append(Carte(' Excuse', 'Excuse', 4.5, 0, 78, True))
        return self.paq

    def melange(self):
        random.shuffle(self.paq)

    def affiche(self):
        # fonction simplement pour tester le tableau
        [print(carte.nom, carte.couleur, carte.valeur, carte.poids, carte.identifiant, carte.bout) for carte in self.paq]

paquet = Paquet()
paquet.creer_paquet()
paquet.melange()
paquet.affiche()

class Game:
    """classe qui regroupe les méthodes permettant de mettre en place la partie en général et coordonne les actions"""
    def __init__(self,nombre_joueurs):
        self.nombre_joueurs = nombre_joueurs
        self.paquet = Paquet()
        self.joueurs = [Player(f"Joueur {i + 1}") for i in range(nombre_joueurs)]
        self.atout = None 
        self.pli = Pile()
        self.score = [0] * nombre_joueurs
        self.joueur_actif = 0 # index du joueur qui joue actuellement
        self.phase = "distribution"

    



cartes_donnees = [
    {"nom": "1 de Coeur", "couleur": "Coeur", "points": 0.5, "poids": 1, "id": "Coeur1"},
    {"nom": "2 de Coeur", "couleur": "Coeur", "points": 0.5, "poids": 2, "id": "Coeur2"},
    {"nom": "3 de Coeur", "couleur": "Coeur", "points": 0.5, "poids": 3, "id": "Coeur3"},
    {"nom": "4 de Coeur", "couleur": "Coeur", "points": 0.5, "poids": 4, "id": "Coeur4"},
    {"nom": "5 de Coeur", "couleur": "Coeur", "points": 0.5, "poids": 5, "id": "Coeur5"},
    {"nom": "6 de Coeur", "couleur": "Coeur", "points": 0.5, "poids": 6, "id": "Coeur6"},
    {"nom": "7 de Coeur", "couleur": "Coeur", "points": 0.5, "poids": 7, "id": "Coeur7"},
    {"nom": "8 de Coeur", "couleur": "Coeur", "points": 0.5, "poids": 8, "id": "Coeur8"},
    {"nom": "9 de Coeur", "couleur": "Coeur", "points": 0.5, "poids": 9, "id": "Coeur9"},
    {"nom": "10 de Coeur", "couleur": "Coeur", "points": 0.5, "poids": 10, "id": "Coeur10"},
    {"nom": "Valet de Coeur", "couleur": "Coeur", "points": 1.5, "poids": 11, "id": "CoeurValet"},
    {"nom": "Cavalier de Coeur", "couleur": "Coeur", "points": 2.5, "poids": 12, "id": "CoeurCavalier"},
    {"nom": "Dame de Coeur", "couleur": "Coeur", "points": 3.5, "poids": 13, "id": "CoeurDame"},
    {"nom": "Roi de Coeur", "couleur": "Coeur", "points": 4.5, "poids": 14, "id": "CoeurRoi"},
    {"nom": "1 de Carreau", "couleur": "Carreau", "points": 0.5, "poids": 1, "id": "Carreau1"},
    {"nom": "2 de Carreau", "couleur": "Carreau", "points": 0.5, "poids": 2, "id": "Carreau2"},
    {"nom": "3 de Carreau", "couleur": "Carreau", "points": 0.5, "poids": 3, "id": "Carreau3"},
    {"nom": "4 de Carreau", "couleur": "Carreau", "points": 0.5, "poids": 4, "id": "Carreau4"},
    {"nom": "5 de Carreau", "couleur": "Carreau", "points": 0.5, "poids": 5, "id": "Carreau5"},
    {"nom": "6 de Carreau", "couleur": "Carreau", "points": 0.5, "poids": 6, "id": "Carreau6"},
    {"nom": "7 de Carreau", "couleur": "Carreau", "points": 0.5, "poids": 7, "id": "Carreau7"},
    {"nom": "8 de Carreau", "couleur": "Carreau", "points": 0.5, "poids": 8, "id": "Carreau8"},
    {"nom": "9 de Carreau", "couleur": "Carreau", "points": 0.5, "poids": 9, "id": "Carreau9"},
    {"nom": "10 de Carreau", "couleur": "Carreau", "points": 0.5, "poids": 10, "id": "Carreau10"},
    {"nom": "Valet de Carreau", "couleur": "Carreau", "points": 1.5, "poids": 11, "id": "CarreauValet"},
    {"nom": "Cavalier de Carreau", "couleur": "Carreau", "points": 2.5, "poids": 12, "id": "CarreauCavalier"},
    {"nom": "Dame de Carreau", "couleur": "Carreau", "points": 3.5, "poids": 13, "id": "CarreauDame"},
    {"nom": "Roi de Carreau", "couleur": "Carreau", "points": 4.5, "poids": 14, "id": "CarreauRoi"},
    {"nom": "1 de Trèfle", "couleur": "Trèfle", "points": 0.5, "poids": 1, "id": "Trèfle1"},
    {"nom": "2 de Trèfle", "couleur": "Trèfle", "points": 0.5, "poids": 2, "id": "Trèfle2"},
    {"nom": "3 de Trèfle", "couleur": "Trèfle", "points": 0.5, "poids": 3, "id": "Trèfle3"},
    {"nom": "4 de Trèfle", "couleur": "Trèfle", "points": 0.5, "poids": 4, "id": "Trèfle4"},
    {"nom": "5 de Trèfle", "couleur": "Trèfle", "points": 0.5, "poids": 5, "id": "Trèfle5"},
    {"nom": "6 de Trèfle", "couleur": "Trèfle", "points": 0.5, "poids": 6, "id": "Trèfle6"},
    {"nom": "7 de Trèfle", "couleur": "Trèfle", "points": 0.5, "poids": 7, "id": "Trèfle7"},
    {"nom": "8 de Trèfle", "couleur": "Trèfle", "points": 0.5, "poids": 8, "id": "Trèfle8"},
    {"nom": "9 de Trèfle", "couleur": "Trèfle", "points": 0.5, "poids": 9, "id": "Trèfle9"},
    {"nom": "10 de Trèfle", "couleur": "Trèfle", "points": 0.5, "poids": 10, "id": "Trèfle10"},
    {"nom": "Valet de Trèfle", "couleur": "Trèfle", "points": 1.5, "poids": 11, "id": "TrèfleValet"},
    {"nom": "Cavalier de Trèfle", "couleur": "Trèfle", "points": 2.5, "poids": 12, "id": "TrèfleCavalier"},
    {"nom": "Dame de Trèfle", "couleur": "Trèfle", "points": 3.5, "poids": 13, "id": "TrèfleDame"},
    {"nom": "Roi de Trèfle", "couleur": "Trèfle", "points": 4.5, "poids": 14, "id": "TrèfleRoi"},
    {"nom": "1 de Pique", "couleur": "Pique", "points": 0.5, "poids": 1, "id": "Pique1"},
    {"nom": "2 de Pique", "couleur": "Pique", "points": 0.5, "poids": 2, "id": "Pique2"},
    {"nom": "3 de Pique", "couleur": "Pique", "points": 0.5, "poids": 3, "id": "Pique3"},
    {"nom": "4 de Pique", "couleur": "Pique", "points": 0.5, "poids": 4, "id": "Pique4"},
    {"nom": "5 de Pique", "couleur": "Pique", "points": 0.5, "poids": 5, "id": "Pique5"},
    {"nom": "6 de Pique", "couleur": "Pique", "points": 0.5, "poids": 6, "id": "Pique6"},
    {"nom": "7 de Pique", "couleur": "Pique", "points": 0.5, "poids": 7, "id": "Pique7"},
    {"nom": "8 de Pique", "couleur": "Pique", "points": 0.5, "poids": 8, "id": "Pique8"},
    {"nom": "9 de Pique", "couleur": "Pique", "points": 0.5, "poids": 9, "id": "Pique9"},
    {"nom": "10 de Pique", "couleur": "Pique", "points": 0.5, "poids": 10, "id": "Pique10"},
    {"nom": "Valet de Pique", "couleur": "Pique", "points": 1.5, "poids": 11, "id": "PiqueValet"},
    {"nom": "Cavalier de Pique", "couleur": "Pique", "points": 2.5, "poids": 12, "id": "PiqueCavalier"},
    {"nom": "Dame de Pique", "couleur": "Pique", "points": 3.5, "poids": 13, "id": "PiqueDame"},
    {"nom": "Roi de Pique", "couleur": "Pique", "points": 4.5, "poids": 14, "id": "PiqueRoi"},
    {"nom": "1 d'Atout", "couleur": "Atout", "points": 4.5, "poids": 101, "id": "Atout1"},
    {"nom": "2 d'Atout", "couleur": "Atout", "points": 0.5, "poids": 102, "id": "Atout2"},
    {"nom": "3 d'Atout", "couleur": "Atout", "points": 0.5, "poids": 103, "id": "Atout3"},
    {"nom": "4 d'Atout", "couleur": "Atout", "points": 0.5, "poids": 104, "id": "Atout4"},
    {"nom": "5 d'Atout", "couleur": "Atout", "points": 0.5, "poids": 105, "id": "Atout5"},
    {"nom": "6 d'Atout", "couleur": "Atout", "points": 0.5, "poids": 106, "id": "Atout6"},
    {"nom": "7 d'Atout", "couleur": "Atout", "points": 0.5, "poids": 107, "id": "Atout7"},
    {"nom": "8 d'Atout", "couleur": "Atout", "points": 0.5, "poids": 108, "id": "Atout8"},
    {"nom": "9 d'Atout", "couleur": "Atout", "points": 0.5, "poids": 109, "id": "Atout9"},
    {"nom": "10 d'Atout", "couleur": "Atout", "points": 0.5, "poids": 110, "id": "Atout10"},
    {"nom": "11 d'Atout", "couleur": "Atout", "points": 0.5, "poids": 111, "id": "Atout11"},
    {"nom": "12 d'Atout", "couleur": "Atout", "points": 0.5, "poids": 112, "id": "Atout12"},
    {"nom": "13 d'Atout", "couleur": "Atout", "points": 0.5, "poids": 113, "id": "Atout13"},
    {"nom": "14 d'Atout", "couleur": "Atout", "points": 0.5, "poids": 114, "id": "Atout14"},
    {"nom": "15 d'Atout", "couleur": "Atout", "points": 0.5, "poids": 115, "id": "Atout15"},
    {"nom": "16 d'Atout", "couleur": "Atout", "points": 0.5, "poids": 116, "id": "Atout16"},
    {"nom": "17 d'Atout", "couleur": "Atout", "points": 0.5, "poids": 117, "id": "Atout17"},
    {"nom": "18 d'Atout", "couleur": "Atout", "points": 0.5, "poids": 118, "id": "Atout18"},
    {"nom": "19 d'Atout", "couleur": "Atout", "points": 0.5, "poids": 119, "id": "Atout19"},
    {"nom": "20 d'Atout", "couleur": "Atout", "points": 0.5, "poids": 120, "id": "Atout20"},
    {"nom": "21 d'Atout", "couleur": "Atout", "points": 4.5, "poids": 121, "id": "Atout21"},
    {"nom": "Excuse", "couleur": "Excuse", "points": 4.5, "poids": 0, "id": "Excuse"},
]

"""cartes = [
    Carte(c["nom"], c["couleur"], c["points"], c["poids"], c["id"])
    for c in cartes_donnees
]"""
