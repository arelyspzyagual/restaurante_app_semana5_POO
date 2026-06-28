# modelos/cliente.py

class Cliente:
    """
    Clase que representa una persona registrada en el sistema del restaurante.
    """
    
    def __init__(self,
                 nombre: str,
                 apellido: str,
                 telefono: str,
                 email: str,
                 edad: int,
                 es_frecuente: bool):
        """
        Constructor de la clase Cliente.
        """
        # Identificadores descriptivos para almacenar
        # la información de cada cliente
        
        self.nombre = nombre
        self.apellido = apellido
        self.telefono = telefono
        self.email = email

        # Tipo de dato numérico entero

        self.edad = edad

        # Tipo de dato lógico

        self.es_frecuente = es_frecuente

    def mostrar_informacion(self) -> str:
        """Retorna una cadena de texto con la información principal del cliente."""

        # Retorna una cadena de texto con la
        # información principal del cliente.

        return (
            f"Cliente: {self.nombre} {self.apellido}\n"
            f"Teléfono: {self.telefono}\n"
            f"Email: {self.email}\n"
            f"Edad: {self.edad}\n"
            f"Es frecuente: {self.es_frecuente}\n"
            f"---------------------------\n"
            )
        #Agregue un separador para mejorar la legibilidad de la salida.
        
    def __str__(self) -> str:
        """Representación en texto del objeto Cliente."""
        return f"{self.nombre} {self.apellido}"