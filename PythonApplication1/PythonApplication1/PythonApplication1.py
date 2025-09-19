def ejer2():
    an = int(input("Ingrese el año:"))

    if (an % 4 == 0 and an % 100 != 0) or an % 400 == 0 : 
        print("Es un año bisiesto")
    else:
        print("No es un año bisiesto")

    if an & 2 == 0:
        print("El año es impar")


def ejer3():
     monto = float(input("Ingrese monto en soles: "))

     print("\n1. Dolares")
     print("2. Euros\n")

     opcion =int(input("Ingrese una opcion: "))

     match opcion:
         case 1:print("Dolares: ", round((monto/3.75),2))
         case 2:print("Euros: ",   round((monto/4.05),2))
         case _:print("Opcion invalida")
import math
def ejer4():
    print("1. Cuadrado")
    print("2. Rectangulo")
    print("3. Triangulo")
    print("4. Circulo\n")

    opcion = int(input("Ingrese una opcion: "))
    
    match opcion:
        case 1:
            lado = int(input("Ingrese un lado: "))
            print("Area del cuadrado: ", lado*lado)
        case 2:
            bse = int(input("Ingrese la base: "))
            alt = int(input("Ingrese la altura: "))
            print("Area del rectangulo: ", (bse*alt))
        case 3:
          bse2 = int(input("Ingrese la base: "))
          alt2 = int(input("Ingrese la altura: "))
          print("Area del rectangulo: ", (bse*alt/2)) 
        case 4:
            radio = float(input("Ingrese la radio: "))
            print("Area del circulo: ", round((math.pi * radio**2),2))
        case _: print("Opcion invalida")