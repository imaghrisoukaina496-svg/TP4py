from abc import ABC, abstractmethod
import math


class ColorMixin:
    def __init__(self, couleur="aucune"):
        self.couleur = couleur

    def couleur_str(self):
        return f" | couleur : {self.couleur}"



class Forme(ABC):
    @abstractmethod
    def aire(self):
        pass

    def __str__(self):
        base = f"{self.__class__.__name__}  aire : {self.aire():.2f}"
        if hasattr(self, "couleur_str"):
            return base + self.couleur_str()
        return base




class Cercle(Forme, ColorMixin):
    def __init__(self, rayon, couleur="aucune"):
        ColorMixin.__init__(self, couleur)
        self.rayon = rayon

    def aire(self):
        return math.pi * self.rayon ** 2


class Rectangle(Forme, ColorMixin):
    def __init__(self, largeur, hauteur, couleur="aucune"):
        ColorMixin.__init__(self, couleur)
        self.largeur = largeur
        self.hauteur = hauteur

    def aire(self):
        return self.largeur * self.hauteur



class Carre(Rectangle):
    def __init__(self, cote, couleur="aucune"):
        super().__init__(cote, cote, couleur)


class Triangle(Forme, ColorMixin):
    def __init__(self, base, hauteur, couleur="aucune"):
        ColorMixin.__init__(self, couleur)
        self.base = base
        self.hauteur = hauteur

    def aire(self):
        return 0.5 * self.base * self.hauteur


if __name__ == "__main__":
    formes = [
        Cercle(3, "rouge"),
        Rectangle(4, 5, "vert"),
        Carre(4, "bleu"),
        Triangle(6, 2, "jaune"),
    ]

    for f in formes:
        print(f)
