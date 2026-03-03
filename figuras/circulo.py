import math
from figuras.figura import Figura
class Circulo(Figura):

    def __init__(self):
        super().__init__()
        self.radio = 0.0
        self.area = 0.0

    def leerDatosCirculo(self):
        self.radio = float(input("Radio: "))

    def calcularArea(self):
        self.area = math.pi * (self.radio ** 2)

    def mostrarDatosCirculo(self):
        print("Radio:", self.radio)
        print("Área:", self.area)