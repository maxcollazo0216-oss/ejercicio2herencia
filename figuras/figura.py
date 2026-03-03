class Figura(object):

    def __init__(self):
        super().__init__()
        self.nombre = ""
        self.color = ""

    def leerDatosFigura(self):
        self.nombre = input("Nombre: ")
        self.color = input("Color: ")

    def mostrarDatosFigura(self):
        print("Nombre:", self.nombre)
        print("Color:", self.color)