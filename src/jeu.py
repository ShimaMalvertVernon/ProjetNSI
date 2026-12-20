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
        """méthode qui ajoute une carte à la main d'un joueur"""
        self.main.append(carte)

    def jouer(self, identifiant):
        """méthode qui parcours la main du joueur à la carte correspondant à l'id"""
        for i, carte in enumerate(self.main):
            if carte.identifiant == identifiant: #.identifiant est une instance de la classe Carte
                return self.main.pop(i)
        raise ValueError

    ## autre méthode autre que enumerate : 
    #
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
        for nbr, couleur in {1: 'Coeur', 2: 'Pique', 3: 'Trèfle', 4: 'Carreau'}.items():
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
        """utilise la méthode shuffle() du module random pour mélanger le paquet de cartes"""
        random.shuffle(self.paq)

    def couper(self):
        """méthode qui sélectionne aléatoirement une valeur entre 3 et 75 pour couper le paquet et le retourner"""
        coupe = random.randint(3, len(self.paq) - 3)
        self.paq = self.paq[coupe:] + self.paq[:coupe] 
        #ici, on récupère les cartes à partir de l'indice de la coupe 
        # jusqu'à la fin du paquet puis on additionne à sa suite la partie inférieur à l'indice du paquet
        # le ":" est l'indicateur de sélection

    def affiche(self):
        """méthodes simplement pour tester le tableau"""
        [print(carte.nom, carte.couleur, carte.valeur, carte.poids, carte.identifiant, carte.bout) for carte in self.paq]

paquet = Paquet()
paquet.creer_paquet()
paquet.melange()
paquet.affiche()

class Game:
    """classe qui regroupe les méthodes permettant de mettre en place la partie en général et coordonne les actions"""
    # deux variables 'constantes' (CHIEN à modifier si on fais à 5 joueurs)
    CHIEN = 6
    DONNE = 3
    def __init__(self, nombre_joueurs):
        self.pioche = Pile()
        self.paquet = Paquet()
        self.paquet.creer_paquet()
        self.paquet.melange()

        self.nombre_joueurs = nombre_joueurs
        self.joueurs = [Player(f"Joueur {i + 1}") for i in range(nombre_joueurs)]

        self.chien = []
        self.atout = None 
        self.pli = Pile()
        
        self.score = [0] * nombre_joueurs
        self.joueur_actif = 0 # index du joueur qui joue actuellement
        self.phase = "distribution"

    def distribuer(self, distribueur=0): #0 correspondra au joueur 1
        """méthode qui permet la distribution des cartes en fonction des mains de chaques joueurs"""
        for carte in self.paquet.paq: # 
            self.pioche.empiler(carte)
        self.paquet.paq.clear() 

        self.chien = [self.pioche.depiler() for _ in range(self.CHIEN)]
        tour = 0
        while not self.pioche.est_vide():
            joueur = self.joueurs[tour % self.nombre_joueurs]
            for _ in range(self.DONNE):
                joueur.recevoir(self.pioche.depiler())
            tour += 1
        self.phase = "Enchère"

    def nouvelle_donne(self):
        ...#une fonction pour récupérer les cartes à chaque fin de manches
        cartes = self.rassembler()
        if len(cartes) != 78:
            raise ValueError()
        
        self.paquet.couper()
        self.distribuer()


"""cartes = [
    Carte(c["nom"], c["couleur"], c["points"], c["poids"], c["id"])
    for c in cartes_donnees
]"""
