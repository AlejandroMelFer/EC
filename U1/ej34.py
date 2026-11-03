def ej_34():
    nums = input("Escribe una secuencia de numeros separados por comas : ")
    lista_de_nums = nums.split(",")
    lista_de_nums_enteros = list(map(int,lista_de_nums))
    suma = sum(lista_de_nums_enteros)
    try:
        media = suma/len(lista_de_nums_enteros)
    except ZeroDivisionError:
        print("La lista no tiene numeros")
    print(f"{lista_de_nums_enteros=}")
    print(f"{suma=}")
    print(f"{media=}")
    
def ej_35():
    lista = [1.22222222,3.444444444,5.5555555]
    for i in lista:
        print(f"{i:.3}", end=" ,")
def ej_19(lista: list,num: int):
    for i in lista:
        if i == num:
            return "Numero encontrado"
            break
    else:
        return "No se ha encontrado el numero"
    
def ej_24(cadena):
    class LargaException(Exception):
        def __init__(self, mensaje):
            super().__init__(mensaje)
    print(cadena[::-1])
    if len(cadena)>10:
        raise LargaException("La cadena es demasiado larga")
              
def ej_26(lista_cadenas: list):
    class CadenasDemasiadoCortasError(Exception):
        pass
    for i in lista_cadenas:
        try:
            if len(i)<3:
                raise CadenasDemasiadoCortasError(f"La cadena {i} demasiado corta")
            else:
                print(i)
        except CadenasDemasiadoCortasError as e:
            print(e)
            
def ej_27(n):
    class FactorialNegativoError(Exception): #Suboptimo
        def __init__(self, *args):
            super().__init__(*args)
    try:
        if n<0:
            print(FactorialNegativoError("No puedes meter un numero negativo"))
        if n == 1:
            return 1
        else:
            return ej_27(n-1)*n
    except FactorialNegativoError as e:
        print(e)
        
def ej_29():
    class Producto:
        def __init__(self,nombre: str, precio: int):
            self.nombre = nombre
            if precio<0:
                raise ValueError("El numero no puede ser negativo")
            else:
                self.precio = precio
    class Carrito:
        def __init__(self):
            self.lista: list[Producto] = [] 
        def añadirProducto(self, prod: Producto):
            self.lista.append(prod)
        def eleminarProducto(self, nom):
            for i in self.lista:
                if i.nombre == nom:
                    self.lista.remove(i)
        def calcularTotal(self):
            return sum(prod.precio for prod in self.lista)
    c1 = Carrito()
    c1.añadirProducto(Producto("Manzana",3))
    c1.añadirProducto(Producto("Pera",3))
    print(c1.calcularTotal())
    c1.eleminarProducto("Manzana")
    print(len(c1.lista))
    
        
def main():
    if __name__ == "__main__":
        ej_26(["gnomo","kk","enano","l"])
        print(ej_27(5))
        ej_29()
        
main()
for i in range(10):
    print(i)