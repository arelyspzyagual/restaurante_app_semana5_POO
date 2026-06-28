# Sistema de Gestión de Restaurante - Programación Orientada a Objetos

**Nombre del estudiante:** Arelys Dayana Pezo Yagual

## Descripción del Sistema
Este proyecto consiste en un sistema básico de gestión de restaurante desarrollado utilizando Programación Orientada a Objetos (POO) en Python. 
El sistema permite registrar productos (platos y bebidas) y clientes, gestionando la información a través de clases modulares y listas.

## Estructura del Proyecto
El proyecto está organizado de la siguiente manera:

restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
└── main.py


## Tipos de Datos Utilizados
- **str**: Para nombres, descripciones, categorías, teléfonos, emails y apellidos.
- **int**: Para cantidad en stock y edad.
- **float**: Para el precio de los productos.
- **bool**: Para indicar si un producto está disponible y si un cliente es frecuente.
- **List**: Para almacenar múltiples objetos de tipo `Producto` y `Cliente` en la clase `Restaurante`.
- **Print**: Para separados y mensajes tipo: `Producto Registrados` y `Clientes Registrados.`


## Reflexión
El uso de **identificadores descriptivos** como `nombre`, `descripcion`, `es_frecuente`, `cantidad_en_stock` mejora considerablemente la legibilidad y comprensión del código. 
Los **tipos de datos adecuados** permiten representar correctamente la información real y evitan errores. 
Además, el uso de **listas** como estructura compuesta facilita el manejo de múltiples objetos de forma eficiente. 
Esta organización modular es fundamental para el desarrollo de aplicaciones más complejas y mantenibles en Python.
Al desarrollar este sistema me di cuenta de lo importante que es usar **identificadores descriptivos**. Nombres como `nombre`, `descripcion`, `precio`, `es_frecuente` o `cantidad_en_stock` hacen que el código sea mucho más fácil de leer y entender, en comparación con nombres cortos.
También comprendí la importancia de elegir bien los **tipos de datos**. Usar `float` para los precios, `int` para la cantidad y `bool` para los estados de disponible o frecuente, ayuda a que la información sea más precisa y evita posibles errores.
Finalmente, el uso de **listas** para guardar los productos y clientes me permitió manejar varios objetos de forma sencilla y organizada. Todo esto dentro de una estructura modular, me ayudó a entender mejor cómo se organiza un proyecto en Python.
Esta actividad me sirvió para reforzar los conceptos básicos de clases.
