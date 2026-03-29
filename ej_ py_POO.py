
class Producto:
    def __init__(self,nombre,precio):
        self.precio=precio
        self.nombre=nombre       


class FacturaItem(Producto):
    def __init__(self,nombre,precio,cantidad) :
        super().__init__(nombre,precio)
        self.cantidad=cantidad
        self.subtotal=precio*cantidad


class Factura:
    def __init__(self):
        self.elementos = []

    def agregar(self, elemento):
        self.elementos.append(elemento)
    
    def total_pagar(self):
        total=0
        for i in self.elementos:
            total+=i.subtotal
        return total

    def mostrar_factura(self):
        print("=== Factura Detallada ===")
        for item in self.elementos:
            print(f"Producto: {item.nombre}")
            print(f"Precio unitario: ${item.precio:.2f}")
            print(f"Cantidad: {item.cantidad}")
            print(f"Subtotal: ${item.subtotal:.2f}")
            print("-" * 20)
        total_a_pagar = self.total_pagar()
        print(f"Total a pagar: ${total_a_pagar:.2f}")

   
menu=(
    f"Agregar producto op 1\n"
    f"Mostrar Factura op 2\n"
    f"salir op 3"

)
Fac=Factura()
while True:
    print(menu)
    op=input("ingrese una opcion ")
    if op=="1":
        nombre=input("ingrese nombre del producto: ")
        while True:
            try:
                precio=int(input("ingrese precio del producto: "))
                break
            except ValueError:
                print("Error: ingrese solo numeros para el precio")
                
        while True:
            try:
                cantidad = int(input("Ingrese cantidad de productos a comprar: "))
                break
            except ValueError:
                print("Error: ingrese solo numeros para la cantidad")
        prod=FacturaItem(nombre,precio,cantidad)
        Fac.agregar(prod)
    elif op =="2":
        
        Fac.mostrar_factura()
        break
    elif op=="3":
        break
    else:
        print("escoge una opcion valida")

















