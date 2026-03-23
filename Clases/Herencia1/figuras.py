class Figura(object):
    def __init__(self, Dibujar, EstablecerColor, ObtenerColor):
        self.Dibujar = Dibujar
        self.EstablecerColor = EstablecerColor
        self.ObtenerColor = ObtenerColor
    def __str__(self):
        return self.Dibujar + " " + self.EstablecerColor + " " + self.ObtenerColor