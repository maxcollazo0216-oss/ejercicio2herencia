from figuras.figura import Figura
from figuras.circulo import Circulo
from figuras.triangulo import Triangulo   
    
def menuPrincipal():
    while True:
         print(":: Menu ::")
         print("1. circulo")
         print("2. triangulo")
         print("3. salir")
         op = int(input("ingrese la opcion: "))
         match(op):
             case 1:
                cir = Circulo()
                cir.leerDatosFigura()
                cir.leerDatosCirculo()
                cir.calcularArea()
                cir.mostrarDatosCirculo()
                cir.mostrarDatosFigura()
                print() 
             case 2:
                tri = Triangulo()
                tri.leerDatosFigura()
                tri.leerDatosTriangulo()
                tri.calcularArea()
                print("********************")
                tri.mostrarDatosTriangulo()
                tri.mostrarDatosFigura()    
                print()
             case 3:
                 print("hasta pronto...")
                 break
             case _:
                 print("opcion invalida, ingrese un valor correcto..")
                 print()