class Auto:
    def __init__(self, codigo, marca, modelo, año, precio):
        self.codigo = codigo
        self.marca = marca
        self.modelo = modelo
        self.año = año
        self.precio = precio

    def getInfo(self):
        print("Codigo:", self.codigo)
        print("Marca:", self.marca)
        print("Modelo:", self.modelo)
        print("Año:", self.año)
        print("Precio: $", self.precio)
        
def menu():
    print("1. Ingresar auto")
    print("2. Mostrar autos")
    print("3. Buscar auto")
    print("4. Vender auto")
    print("5. Mostrar ventas")
    print("6. Financiar auto")
    print("7. Test drive")
    print("8. Salir")
    opcion = int(input("Ingrese una opcion: "))
    return opcion

class Concesionaria:
    def __init__(self, nombre):
        self.nombre = nombre
        self.autos = []
        self.ventas = []

    def ingresar_auto(self, auto):
        self.autos.append(auto)
        print("Auto ingresado correctamente.")

    def mostrar_autos(self):
        print("AUTOS DISPONIBLES")

        if len(self.autos) == 0:
            print("No hay autos disponibles.")
        else:
            for auto in self.autos:
                auto.getInfo()

    def buscar_auto(self, codigo):
        for auto in self.autos:
            if auto.codigo == codigo:
                return auto
            
    def vender_auto(self, codigo):
        auto = self.buscar_auto(codigo)

        if auto != None:
            self.autos.remove(auto)
            self.ventas.append(auto)
            print("Auto vendido correctamente.")
        else:
            print("El auto no esta disponible.")

    def mostrar_ventas(self):
        print("AUTOS VENDIDOS")

        if len(self.ventas) == 0:
            print("Todavia no hay ventas.")
        else:
            for auto in self.ventas:
                print(auto.marca, auto.modelo,
                      "Precio: $", auto.precio)

    def financiar(self, codigo, cuotas):
        auto = self.buscar_auto(codigo)

        if auto != None:
            if cuotas > 0:
                valor = auto.precio / cuotas
                print("Valor de cada cuota: $", valor)
            else:
                print("Cantidad de cuotas incorrecta.")
        else:
            print("El auto no esta disponible.")

    def test_drive(self, codigo):
        auto = self.buscar_auto(codigo)

        if auto != None:
            print("Test drive solicitado para:",
                  auto.marca, auto.modelo)
        else:
            print("El auto no esta disponible.")