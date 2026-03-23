from Clases.Herencia1.figuras import Figura
class Triangulo(Figura):
    def __init__(self, Dibujar, EstablecerColor, ObtenerColor):
        super().__init__(Dibujar, EstablecerColor, ObtenerColor)
    def Base(self):
        print("Base")
    def Altura(self):
        print("Altura")