# servicios/restaurante.py

from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    """
    Clase que administra listas de productos y clientes registrados
    en el sistema del restaurante.
    """
    def __init__(self):
        self.productos = []     
        self.clientes = []       

    def agregar_producto(self, producto) -> None:

        #Agrega un objeto Producto a la lista.
        self.productos.append(producto)
    
    def agregar_cliente(self, cliente) -> None:

        #Agrega un objeto Cliente a la lista.
        self.clientes.append(cliente)

    def mostrar_productos(self) -> None:

        #Recorre la lista de productos y muestra cada objeto almacenado.
        print("=== Productos del restaurante ===")
        for producto in self.productos:
            print(producto.mostrar_informacion())

    def mostrar_clientes(self) -> None:
        #Recorre la lista de clientes y muestra cada objeto almacenado.
        print("=== Clientes del restaurante ===")
        for cliente in self.clientes:
            print(cliente.mostrar_informacion())

    def __str__(self):
        return f"Productos: {len(self.productos)} | Clientes: {len(self.clientes)}"