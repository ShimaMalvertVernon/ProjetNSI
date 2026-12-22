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

    def empiler(self, carte):
        """méthode qui ajouter une carte en haut de pile"""
        self.contenu.append(carte)

    def depiler(self):
        """méthode qui défausse la pile si elle n'est pas déjà vide"""
        if self.est_vide():
            raise IndexError("rien à dépiler")
        return self.contenu.pop()

    def taille(self):
        """méthode qui renvoie la taille de la pile"""
        return len(self.contenu)
class Carte:
    """classe qui regroupe les méthodes regroupe nom, couleur, valeur et identifiant des 78 cartes"""
    def __init__(self, nom, couleur, valeur, poids, identifiant, bout):
        self.nom = nom
        self.couleur = couleur
        self.valeur = valeur
        self.poids = poids
        self.identifiant = identifiant
        self.bout = bout

class Player:
    """classe qui regroupe les méthodes permettant de representer la main du joueur"""
    def __init__(self, n):
        self.main = []
        self.nom = n

    def recevoir(self, carte):
        """méthode qui ajoute une carte à la main d'un joueur"""
        self.main.append(carte)

    def trier(self):
            for i in range(1, len(self.main)):
                val = self.main[i]
                j = i - 1
                while j >= 0 and self.main[j].identifiant > val.identifiant:
                    self.main[j + 1] = self.main[j]
                    j -= 1
                self.main[j + 1] = val

    def jouer(self, identifiant):
        """méthode qui parcours la main du joueur à la carte correspondant à l'id"""
        for i, carte in enumerate(self.main):
            if carte.identifiant == identifiant: #.identifiant est une instance de la classe Carte
                return self.main.pop(i)
        raise ValueError("dans la méthode player.jouer() - carte manquante dans la main")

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
        self.paq.clear() # vide la paquet au cas où pour éviter les accumulations de cartes par erreurs
        # fonction qui remplie le tableau
        for nbr, couleur in {1: 'Coeur', 2: 'Pique', 3: 'Trèfle', 4: 'Carreau'}.items():
            # si la carte est une couleur on fait une itération pour définir sa valeur et sa couleur avec les autres attributs
            for valeur, nom in {1: '1' , 2: '2', 3: '3', 4: '4', 5: '5', 6: '6', 7: '7', 8: '8', 9: '9', 10: '10', 11: 'Valet', 12: 'Cavalier', 13: 'Dame', 14: 'Roi'}.items():
                self.paq.append(Carte(nom + ' de ' + couleur, couleur, max(0.5, valeur - 9.5), valeur, nbr * 14 - 14 + valeur, False))
        for k in range(1, 22):
            # si c'est un atout, sa couleur est 'atout', sa valeur est comme une carte classique (sauf les bouts) mais leur poids change 
            if k == 1 or k == 21:
                self.paq.append(Carte(str(k) + " d'atout", 'atout', 4.5, 100 + k, 56 + k, True))
            else:
                self.paq.append(Carte(str(k) + " d'atout", 'atout', 0.5, 100 + k, 56 + k, False))
        # l'excuse est une carte unique donc définit sans itération
        self.paq.append(Carte('Excuse', 'Excuse', 4.5, 0, 78, True))
        return self.paq

    def melange(self):
        """utilise la méthode shuffle() du module random pour mélanger le paquet de cartes"""
        random.shuffle(self.paq)

    def couper(self):
        """méthode qui sélectionne aléatoirement une valeur entre 3 et 75 pour couper le paquet et le retourner"""
        if len(self.paq) != 78:
            raise ValueError("méthode paquet.couper() - erreur sur le nombre de cartes dans le paquet")
        coupe = random.randint(3, len(self.paq) - 3)
        self.paq = self.paq[coupe:] + self.paq[:coupe] 
        #ici, on récupère les cartes à partir de l'indice de la coupe 
        # jusqu'à la fin du paquet puis on additionne à sa suite la partie inférieur à l'indice du paquet
        # le ":" est l'indicateur de sélection

    def affiche(self):
        """méthodes simplement pour tester le tableau"""
        [print(carte.nom, carte.couleur, carte.valeur, carte.poids, carte.identifiant, carte.bout) for carte in self.paq]


def tester_paquet():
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

        if nombre_joueurs not in (3, 4):
            raise ValueError("Game.__init__() - nombre de joueurs incorrect")
        self.nombre_joueurs = nombre_joueurs

        self.joueurs = [Player(f"Joueur {i + 1}") for i in range(nombre_joueurs)]
        self.distributeur = 0

        self.chien = []
        self.atout = None 
        self.pli = Pile()
        self.carte_jouees = []
        
        self.score = [0] * nombre_joueurs
        self.joueur_actif = 0 # index du joueur qui joue actuellement
        self.phase = "distribution"

    def distribuer(self, distributeur=0): #0 correspondra au joueur 1
        """méthode qui permet la distribution des cartes en fonction des mains de chaques joueurs"""
        if len(self.paquet.paq) != 78:
            raise ValueError('dans la méthode game.distribuer() - erreur dans le nombre de cartes dans le paquet')
        if not 0 <= distributeur <= self.nombre_joueurs:
            raise ValueError("dans la méthode game.distribuer() - erreur avec l'index du distributeur actuel")
        self.pioche = Pile()
        for carte in self.paquet.paq: # 
            self.pioche.empiler(carte)
        self.paquet.paq.clear() 

        self.chien = [self.pioche.depiler() for _ in range(self.CHIEN)]
        tour = 1
        while not self.pioche.est_vide():
            joueur = self.joueurs[(distributeur + tour) % self.nombre_joueurs] # par exemple, si on en est au distributeur 3, alors sur les 4 joueurs, on en revient à l'indice 0, soit le premier joueur/distribueur 0
            for _ in range(self.DONNE):
                joueur.recevoir(self.pioche.depiler())
            tour += 1

        self.distributeur = self.joueur_actif = distributeur
        self.phase = "Enchère"

    def rassembler_plis(self):
        """méthode pour rassembler tous les plis des joueurs afin d'en refaire un paquet"""
        cartes = []  #nouvelle liste qui contiendra toutes les cartes

        for joueur in self.joueurs:
            cartes.extend(joueur.main) #.extend() est une méthode de python qui permet de fusionner deux listes python à la suite. Avec append() on aurait imbriqué les listes
        cartes.extend(self.chien)
        cartes.extend(self.pli.contenu)
        cartes.extend(self.carte_jouees)
        cartes.extend(self.pioche.contenu)
        cartes.extend(self.paquet.paq)

        if len(cartes) != 78:
            raise ValueError('dans la méthode rassembler_plis() - erreur dans le nombre de cartes dans le paquet')

        identifiants = [carte.identifiant for carte in cartes]
        if len(set(identifiants)) != 78: #.set() sert à supprimer les doublons, un peu comme "DISTINCT" en SQL
            raise ValueError('dans la méthode rassembler_plis() - nombre de cartes non respectées')

        # on retire toutes les cartes chacunes des variables une fois la fusion établit
        for joueur in self.joueurs:
            joueur.main.clear()
        self.chien.clear()
        self.pli.contenu.clear()
        self.carte_jouees.clear()
        self.pioche.contenu.clear()
        self.paquet.paq.clear()

        
        return cartes

    def nouvelle_donne(self):
        """méthode pour refaire une donne au cours d'une même session de jeu"""
        self.paquet.paq = self.rassembler_plis()
        self.paquet.couper()
        distributeur = (self.distributeur + 1) % self.nombre_joueurs
        self.distribuer(distributeur)


    def main_du_joueur(self, numero):
        if not 1 <= numero <= self.nombre_joueurs:
            raise ValueError('dans la méthode Game.main_du_joueur() - erreur dans le nombre de joueurs')
        joueur = self.joueurs[numero - 1]
        return [carte for carte in joueur.main] # vars() une méthode pour renvoyer le dictionnaire, utile pour la conversion d'un objet pour le jsonify de Flask (à vérifier)
        # /!\ Noa regarde


    def carte_au_pli(self, num, identifiant):
        """méthode pour mettre telle carte dans le plis actuel"""
        if not 1 <= num <= self.nombre_joueurs:
            raise ValueError('méthode Game.carte_au_pli() - erreur sur le nombre de joueur')
        i = num - 1
        if i != self.joueur_actif:
            raise ValueError('méthpde Game.carte_au_pli() - erreur dans le tour du joueur')
        elif self.pli.taille() >= self.nombre_joueurs:
            raise ValueError('méthode Game.carte_au_pli() - pli déjà au complet')

        carte = self.joueurs[i].jouer(identifiant)
        self.pli.empiler(carte)
        self.joueur_actif = (self.joueur_actif + 1) % self.nombre_joueurs



"""cartes = [
    Carte(c["nom"], c["couleur"], c["points"], c["poids"], c["id"])
    for c in cartes_donnees
]"""
