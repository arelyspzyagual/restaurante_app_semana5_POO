# main.py

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def main():
    # CREACIÓN DE OBJETOS PRODUCTO
    producto1 = Producto(
        "Encocado de Camarón",
        "Camarones cocinados en salsa de coco, acompañados de arroz y patacones.",
        "Platos Fuertes",
        12.50,
        15,
        True
    )
    
    producto2 = Producto(
        "Encebollado",
        "Caldo tradicional con albacora, yuca, cebolla encurtida y cilantro.",
        "Sopas",
        6.25,
        10,
        True
    )

    producto3 = Producto(
            "Jugo de Naranja",
            "Jugo natural de naranja recién exprimido",
            "Bebida",
            4.50,
            12,
            True
   )

    producto4 = Producto(
            "Coca Cola",
            "Refresco de cola",
            "Bebida",
            3.00,
            15,
            False
   )
    # CREACIÓN DE OBJETOS CLIENTE
    cliente1 = Cliente(
        "Ross",
        "Yagual",
        "0967378976",
        "ross15yagual@email.com",
        28,
        True
    )

    cliente2 = Cliente(
        "Yairh",
        "Pezo",
        "0962872706",
        "yairh18mhb@email.com",
        35,
        False
    )

    cliente3 = Cliente(
            "Abby",
            "Quiroz",
            "0964328902",
            "abbyyyquiroz@email.com",
            28,
            True
        )
    
    
    # Creación de un objeto Restaurante
    restaurante = Restaurante()
    
    # Registro de objetos en las listas

    restaurante.agregar_producto(producto1)
    restaurante.agregar_producto(producto2)
    restaurante.agregar_producto(producto3)
    restaurante.agregar_producto(producto4)

    restaurante.agregar_cliente(cliente1)
    restaurante.agregar_cliente(cliente2)
    restaurante.agregar_cliente(cliente3)

    # Visualización de la información almacenada
    print("=== PRODUCTOS REGISTRADOS ===")
    restaurante.mostrar_productos()
    
    print("\n=== CLIENTES REGISTRADOS ===")
    restaurante.mostrar_clientes()

# Punto de inicio del programa
if __name__ == "__main__":
    main()