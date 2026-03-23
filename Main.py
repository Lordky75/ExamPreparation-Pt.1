from Clases.Herencia2.circulos import Circulo
from Clases.Herencia2.triangulos import Triangulo
from Clases.Herencia2.rectangulos import Rectangulo
def main():
    ci = Circulo("O", "Rojo", "Color primo")
    print(ci)
    ci.Radio()
    tri = Triangulo("^", "Amarillo", "Combinar verde y naranja")
    print(tri)
    tri.Base()
    tri.Altura()   
    rect = Rectangulo("[]", "Negro", "Combinar azul, rojo y amarillo")
    print(rect)
    rect.Punto1()
    rect.Punto2()
if __name__ == "__main__":
        main()    