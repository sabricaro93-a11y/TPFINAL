from concesionaria import *

concesionaria = Concesionaria("Autos del Futuro")

opcion = 1

while opcion !=0:
    opcion = menu()

    if opcion == 1:
        codigo = int(input("Codigo del auto: "))
        marca = input("Marca: ")
        modelo = input("Modelo: ")
        año = int(input("Año: "))
        precio = float(input("Precio: "))

        auto = Auto(codigo, marca, modelo, año, precio)
        concesionaria.ingresar_auto(auto)

    elif opcion == 2:
        concesionaria.mostrar_autos()

    elif opcion == 3:
        codigo = int(input("Ingrese el codigo del auto: "))
        concesionaria.vender_auto(codigo)

    elif opcion == 4:
        codigo = int(input("Ingrese el codigo del auto: "))
        cuotas = int(input("Ingrese la cantidad de cuotas: "))
        concesionaria.financiar(codigo, cuotas)

    elif opcion == 5:
        codigo = int(input("Ingrese el codigo del auto: "))
        concesionaria.test_drive(codigo)

    elif opcion == 6:
        concesionaria.mostrar_ventas()

    elif opcion == 0:
        print("¡Espero que hayamos cumplido tus expectativas!")

    else:
        print("Opcion incorrecta.")