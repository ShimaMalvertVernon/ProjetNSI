class Pile:
    """classe qui regroupe les méthodes permettant la mise en marche d'une pile"""
    def __init__(self):
        self.contenu = []

    def est_vide(self):
        return len(self.contenu) == 0

    def empiler(self, v):
        return self.contenu.append(v)

    def depiler(self):
        if self.est_vide():
            raise IndexError()
        return self.contenu.pop()




