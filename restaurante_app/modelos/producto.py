# modelos/producto.py

class Producto:
    """
    Clase que representa un producto (plato, bebida, etc.) 
    disponible en el restaurante.
    """
    
    def __init__(self, 
                 nombre: str, 
                 descripcion: str, 
                 categoria: str, 
                 precio: float, 
                 cantidad: int, 
                 disponible: bool = True):
        """
        Constructor de la clase Producto.
        """
        # Identificadores descriptivos para almacenar
        # la información de cada producto.
         
        self.nombre = nombre
        self.descripcion = descripcion
        self.categoria = categoria

        # Tipos de datos numéricos

        self.precio = precio
        self.cantidad = cantidad      

        # Tipo de dato lógico

        self.disponible = disponible

    def mostrar_informacion(self) -> str:
        """Muestra la información del producto."""
        return (f"Producto: {self.nombre}\n"
                f"Descripción: {self.descripcion}\n"
                f"Categoría: {self.categoria}\n"
                f"Precio: ${self.precio}\n"
                f"Cantidad en stock: {self.cantidad}\n"
                f"Disponible: {self.disponible}\n"
                f"---------------------------") 
    
            #Agregue un separador para mejorar la legibilidad de la salida.

    def __str__(self) -> str:
        """Representación en texto del producto."""
        return self.nombre + " - $" + str(self.precio)