"""fichier python qui gère la majorité du fonctionnement du jeu
    Les règles sont principalement gérées en python"""
## /!\ éviter de diverger le python au javascript
import random



class Pile:
    """Classe qui représente une pile de carte
        Fonctionnement selon le LIFO
        Utilisée pour la pioche et les plis"""
    
    def __init__(self):
        """Chaque nouvelle pile commence avec une nouvelle liste"""
        self.contenu = []

    def est_vide(self):
        """Renvoie True si la pile ne contient aucune cartes"""
        return len(self.contenu) == 0

    def empiler(self, carte):
        """Ajoute une carte en haut de pile"""
        self.contenu.append(carte)
        # append() ajoute l'élément en fin de liste

    def depiler(self):
        """Défausse la pile si elle n'est pas déjà vide et renvoie sa valeur"""
        if self.est_vide():
            raise IndexError("Erreur avec la méthode Pile.depiler() - rien à dépiler")
        return self.contenu.pop()
        # pop() retire le dernier élément d'une liste et la renvoie

    def taille(self):
        """Renvoie la taille, soit le nombre de cartes, de la pile"""
        return len(self.contenu)

class Carte:
    """classe qui représente et identifie chacunes des 78 cartes de tarot"""
    def __init__(self, nom, couleur, valeur, poids, identifiant, bout):
        self.nom = nom
        self.couleur = couleur
        self.valeur = valeur
        self.poids = poids
        self.identifiant = identifiant
        self.bout = bout

class Player:
    """classe qui représente un joueur et sa main
        méthodes pour recevoir, trier et jouer ses cartes"""
    
    def __init__(self, nom):
        self.main = []
        self.nom = nom

    def recevoir(self, carte):
        """Ajoute une nouvelle carte à sa main"""
        self.main.append(carte)

    def trier(self):
        """Trie les cartes de la main selon les identifiants correspondants
            tri par insertion"""
        for i in range(1, len(self.main)):
            val = self.main[i]
            #carte à repositionner
            j = i - 1
            #comparaison avec la carte précedente
            while j >= 0 and self.main[j].identifiant > val.identifiant:
            # Tant que l'on a pas atteint le début de la liste et que la carte précédente possède une id. supérieur 
                self.main[j + 1] = self.main[j]
                # on décale la carte d'une place vers la droite de la liste
                j -= 1
                # on recule pour comparer la carte encore précédente
            self.main[j + 1] = val

    def jouer(self, identifiant):
        """Retire une carte de la main si l'identifiant correspond"""
        for i, carte in enumerate(self.main):
        # Via enumerate() on obtient la position de la carte et la carte elle même
            if carte.identifiant == identifiant:
                return self.main.pop(i)
                #On retire la carte en position i et on la joue
        raise ValueError("dans la méthode player.jouer() - carte manquante dans la main")

class Paquet:
    """classe qui gère le paquet de carte et permet autant de créer, mélanger, couper, et d'afficher le paquet"""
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
        """Coupe le paquet à un indice aléatoire entre 3 et 75"""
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


if __name__ == "__main__":
# ...
    paquet = Paquet()
    paquet.creer_paquet()
    paquet.melange()
    paquet.affiche()


class Game:
    """classe qui permet de mettre en place la partie en général et coordonne les actions"""
    CHIEN = 6
    DONNE = 3
    # deux variables 'constantes' (CHIEN à modifier si on fais à 5 joueurs)
    def __init__(self, nombre_joueurs):
        self.pioche = Pile()
        self.paquet = Paquet()
        self.paquet.creer_paquet()
        self.paquet.melange()

        if nombre_joueurs not in (3, 4):
        #vérifie le nb de joueurs autorisés
            raise ValueError("Game.__init__() - nombre de joueurs incorrect")
        self.nombre_joueurs = nombre_joueurs

        self.joueurs = [Player(f"Joueur {i + 1}") for i in range(nombre_joueurs)]
        self.distributeur = 0

        self.chien = []
        self.atout = None 
        self.pli = Pile()
        self.pli_gagne = [[] for _ in range(nombre_joueurs)] #liste de liste de chaques joueurs
        self.dernier_pli = []
        
        self.score = [0] * nombre_joueurs
        self.joueur_actif = 0 # index du joueur qui joue actuellement
        self.phase = "distribution"

    def distribuer(self, distributeur=0): #0 correspondra au joueur 1
        """Distribue les cartes entre les différents joueurs créé et créé le chien
            distribution commençant par le joueur suivant le distributeur
            trois cartes par joueurs + une carte au chien par rotations"""
        
        if len(self.paquet.paq) != 78:
            raise ValueError('dans la méthode game.distribuer() - erreur dans le nombre de cartes dans le paquet')

        if self.chien or not self.pli.est_vide():
            raise ValueError('dans la méthode game.distribuer() - erreur avec des cartes toujours en jeu')
        
        if not 0 <= distributeur < self.nombre_joueurs:
            raise ValueError("dans la méthode game.distribuer() - erreur avec l'index du distributeur actuel")
        
        self.pioche = Pile()
        for carte in self.paquet.paq:
            self.pioche.empiler(carte)

        self.paquet.paq.clear() 

        tour = 1
        while not self.pioche.est_vide():
            joueur = self.joueurs[(distributeur + tour) % self.nombre_joueurs]
            # permet de sélectionner le bon joueur qui doit distribuer
            for _ in range(self.DONNE):
                joueur.recevoir(self.pioche.depiler())
            if len(self.chien) < self.CHIEN:
                self.chien.append(self.pioche.depiler())
            tour += 1

        self.distributeur = distributeur
        self.joueur_actif = (distributeur + 1) % self.nombre_joueurs
        self.phase = "Enchère"

    def rassembler_plis(self):
        """Rassemble toutes les cartes de la partie
            vérifie qu'il n'y a pas d'erreurs dans les cartes"""
        cartes = []  #nouvelle liste qui contiendra toutes les cartes

        for joueur in self.joueurs:
            cartes.extend(joueur.main) #.extend() est une méthode de python qui permet de fusionner deux listes python à la suite. Avec append() on aurait imbriqué les listes
        cartes.extend(self.chien)
        cartes.extend(self.pli.contenu)
        for plis in self.pli_gagne:
            cartes.extend(plis)
        cartes.extend(self.pioche.contenu)
        cartes.extend(self.paquet.paq)

        if len(cartes) != 78:
            raise ValueError('dans la méthode rassembler_plis() - erreur dans le nombre de cartes dans le paquet')

        identifiants = [carte.identifiant for carte in cartes]
        if set(identifiants) != set(range(1, 79)): #.set() sert à supprimer les doublons, un peu comme "DISTINCT" en SQL
            raise ValueError('dans la méthode rassembler_plis() - nombre de cartes non respectées')

        # on retire toutes les cartes chacunes des variables une fois la fusion établit
        for joueur in self.joueurs:
            joueur.main.clear()
        self.chien.clear()
        self.pli.contenu.clear()
        for plis in self.pli_gagne:
            plis.clear()
        self.pioche.contenu.clear()
        self.paquet.paq.clear()

        return cartes

    def nouvelle_donne(self):
        """Prépare une nouvelle donne pour procédé dans une seule et même session
            Rassemble > coupe > distribue à nouveau"""
        self.paquet.paq = self.rassembler_plis()
        self.paquet.couper()
        distributeur = (self.distributeur + 1) % self.nombre_joueurs
        self.distribuer(distributeur)

    def carte_valide(self, i, couleur, carte_jouee, meilleur_carte):
        """Cette fonction répertorie toutes les règles pour pouvoir poser une carte.
            On revoie True si la carte est acceptée dans le pli et False sinon"""
        # si le joueur n'a pas la carte
        if carte_jouee not in self.joueurs[i].main:
            return False
        
        # si le joueur est le premier à poser une carte
        if couleur is None:
            return True
        
        # si le joueur pose l'excuse
        elif carte_jouee.couleur == 'Excuse':
            return True
        
        # si il n'y a que l'excuse dans le pli
        elif couleur == 'Excuse':
            return True
      
        # si le joueur ne joue pas la couleur demandée alors qu'il l'a dans son jeu
        elif carte_jouee.couleur != couleur and any(c.couleur == couleur for c in self.joueurs[i].main): # any pour se traduire par: "Pour toute carte de telle sorte dans telle liste:"
            return False
       
        # si le joueur joue une carte d'une couleur différente de celle demandée mais qu'il ne l'a pas dans son jeu
        elif carte_jouee.couleur != couleur:
            #si c'est un atout
            if carte_jouee.couleur == 'atout' and not any(c.couleur == couleur for c in self.joueurs[i].main):
                # si il y a déja un atout, l'atout posé doit être plus grand
                # (on se sert donc de l'identifiant car il est raccord avec la puissance des atouts et les cartes de couleurs ont toutes un identifiant plus bas)
                if meilleur_carte is not None and meilleur_carte.identifiant < carte_jouee.identifiant:
                    return True
                # si l'identifiant est plus grand alors qu'on joue un atout c'est que l'atout est plus fort
                elif meilleur_carte is not None and any(c.couleur == 'atout' and c.identifiant > meilleur_carte.identifiant for c in self.joueurs[i].main):
                    return False
                # si le joueur n'a aucun atout plus grand, il pisse
                else:
                    return True
            # si ce n'est pas un atout alors que le joueur en a dans son jeu
            elif carte_jouee.couleur != couleur and carte_jouee.couleur != 'atout' and any(c.couleur == 'atout' for c in self.joueurs[i].main):
                return False
            # si le joueur n'a pas d'atouts
            elif carte_jouee.couleur != couleur and carte_jouee.couleur != 'atout' and not any(c.couleur == 'atout' for c in self.joueurs[i].main):
                return True
            
        # si on passe toutes ces contraintes c'est normalement bon
        return True


    def couleur(self):
        for carte in self.pli.contenu:
            if carte.couleur != "Excuse":
                return carte.couleur
        return None

    def meilleur_carte(self): 
        meilleur = None
        for carte in self.pli.contenu:
            if carte.couleur == 'atout':
                if meilleur is None or carte.identifiant > meilleur.identifiant:
                    meilleur = carte
        return meilleur


    def carte_au_pli(self, num, identifiant):
        """Permet à un joueur de déposer une carte dans le pli actuel"""
        # vérifie le numéro du joueur
        if not 0 <= num <= self.nombre_joueurs - 1:
            return False
        i = num
        # vérifie s'il s'agit bien du tour du bon joueur
        if i != self.joueur_actif:
            return False
        #vérifie que le pli n'est pas déjà au complet
        if self.pli.taille() >= self.nombre_joueurs:
            return False

        carte = None
        for c in self.joueurs[i].main:
            if c.identifiant == identifiant:
                carte = c
        if carte is None:
            return False
        if not self.carte_valide(i, self.couleur(), carte, self.meilleur_carte()):
            return False
        self.joueurs[i].jouer(identifiant)
        self.pli.empiler(carte)
        self.joueur_actif = (self.joueur_actif + 1) % self.nombre_joueurs
        return True
        
        
    def main_du_joueur(self, numero):
        """Renvoie un dictionnaire traitable par le flask pour l'envoyer sous forme du javascript
            notamment pour les boutons de cartes"""
        if not 1 <= numero <= self.nombre_joueurs:
            raise ValueError("numéro de joueur incorrect")
        joueur = self.joueurs[numero - 1]
        return [dict(vars(carte)) for carte in joueur.main]
        # on créé un nouveau dictionnaire avec les valeurs elles mêmes

    def fin_pli(self):
        """Détermine le gagnant du pli"""
        if self.pli.taille() != self.nombre_joueurs:
            raise ValueError("Game.fin_pli() - pli incomplet")
        joueur = self.joueur_actif #correspond à celui qui a ouvert le pli puisque game.carte_au_pli() avance le joueur actif d'1

        carte_gagnante = self.meilleur_carte()
        if carte_gagnante is None:
        # si il n'y a pas d'atouts
            couleur = self.couleur()
            for carte in self.pli.contenu:
                if carte.couleur == couleur:
                    if carte_gagnante is None or carte.poids > carte_gagnante.poids:
                    #selectionne la carte de la bonne couleur avec le pois le plus élevé
                        carte_gagnante = carte

        position = self.pli.contenu.index(carte_gagnante)
        gagnant = (joueur + position) % self.nombre_joueurs
        self.dernier_pli = list(self.pli.contenu)
        while not self.pli.est_vide():
            self.pli_gagne[gagnant].append(self.pli.depiler())
        self.joueur_actif = gagnant
        return gagnant


# creer fonction qui permettrait d'enregistrer le pli

class Bot :
    """création d'un bot avec lequel jouer, possédant deux niveau de difficulté : facile, qui correspond à un tirage aléatoire des cartes de sa main, et difficile qui correspond à un tirage plus réfléchi"""
    def __init__(self, nom, niveau = 'facile'):
        self.main = []
        self.nom = nom
        self.niveau = niveau
    def coups_legaux(self, game, index_joueur):
        couleur_demandee = game.couleur()
        meilleur = game.meilleur_carte()
        return [
            carte
            for carte in self.main
            if game.carte_valide(index_joueur, couleur_demandee, carte, meilleur)
        ]

    def _score_defausse(self, carte):
        """Plus le score est bas, plus la carte est sacrifiable."""
        if carte.couleur == "Excuse":
            return 1000
        if carte.identifiant in (57, 77):  # Petit (1) et 21 d'atout
            return 900
        if carte.couleur == "atout":
            return 200 + carte.poids
        return carte.poids

    def choisir_carte(self, game, index_joueur):
        legales = self.coups_legaux(game, index_joueur)
        if not legales:
            raise RuntimeError(f"Aucun coup légal trouvé pour {self.nom}")

        if self.niveau == "aleatoire":
            return random.choice(legales)

        couleur_demandee = game.couleur()
        meilleur_actuel = game.meilleur_carte()

        # 1. Ouverture du pli : éviter d'ouvrir avec un Bout ou l'Excuse si possible
        if couleur_demandee is None:
            non_bouts = [c for c in legales if not c.bout and c.couleur != "Excuse"]
            pool = non_bouts if non_bouts else legales
            # Privilégier une petite carte de couleur, sinon un petit atout
            couleurs = [c for c in pool if c.couleur != "atout"]
            if couleurs:
                return min(couleurs, key=lambda c: c.poids)
            return min(pool, key=lambda c: c.poids)

        # 2. Coups gagnants potentiels (si un atout est déjà maître, il faut le battre)
        if meilleur_actuel is None:
            gagnantes = [
                c for c in legales
                if c.couleur == couleur_demandee or c.couleur == "atout"
            ]
        else:
            gagnantes = [
                c for c in legales
                if c.couleur == "atout" and c.poids > meilleur_actuel.poids
            ]
            if not gagnantes and couleur_demandee != "atout":
                gagnantes = [
                    c for c in legales
                    if c.couleur == couleur_demandee and c.poids > meilleur_actuel.poids
                ]

        # Si on peut prendre le pli sans gaspiller un Bout inutilement :
        if gagnantes:
            sans_bout = [c for c in gagnantes if not c.bout]
            pool = sans_bout if sans_bout else gagnantes
            return min(pool, key=lambda c: c.poids)

        # 3. Sinon, on pisse / défausse la carte la moins précieuse
        return min(legales, key=self._score_defausse)