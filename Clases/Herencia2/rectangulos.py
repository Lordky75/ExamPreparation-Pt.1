from Clases.Herencia1.figuras import Figura
class Rectangulo(Figura):
    def __init__(self, Dibujar, EstablecerColor, ObtenerColor):
        super().__init__(Dibujar, EstablecerColor, ObtenerColor)
    def Punto1(self):
        print("Punto1")
    def Punto2(self):
        print("Punto2")