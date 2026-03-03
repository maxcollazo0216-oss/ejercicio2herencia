from figuras.figura import Figura
class Triangulo(Figura):

    def __init__(self):
        super().__init__()
        self.base = 0.0
        self.altura = 0.0
        self.area = 0.0

    def leerDatosTriangulo(self):
        self.base = float(input("Base: "))
        self.altura = float(input("Altura: "))

    def calcularArea(self):
        self.area = (self.base * self.altura) / 2

    def mostrarDatosTriangulo(self):
        print("Base:", self.base)
        print("Altura:", self.altura)
        print("Área:", self.area)