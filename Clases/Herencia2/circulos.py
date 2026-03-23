from Clases.Herencia1.figuras import Figura
class Circulo(Figura):
    def __init__(self, Dibujar, EstablecerColor, ObtenerColor):
        super().__init__(Dibujar, EstablecerColor, ObtenerColor)
    def Radio(self):
        print("Radio")