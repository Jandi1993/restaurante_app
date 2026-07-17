# Sistema de Gestión de Restaurante (restaurante_app)

Este proyecto corresponde a la actividad práctica de la *Semana 8* de la asignatura *Programación Orientada a Objetos* de la *Universidad Estatal Amazónica*. Consiste en una aplicación modular en Python para la gestión básica de productos, bebidas y clientes de un restaurante mediante una interfaz de consola interactiva.

El objetivo principal es evidenciar una correcta distribución de responsabilidades y la aplicación práctica de los principios de diseño *SOLID* (Responsabilidad Única, Abierto/Cerrado y Sustitución de Liskov).

---

## 📂 Estructura del Proyecto

El sistema se encuentra estrictamente organizado de forma modular, separando las entidades de datos de los servicios de lógica de negocio y del punto de entrada:

```text
restaurante_app/
│
├── modelos/                  # Capa de datos y entidades de negocio
│   ├── _init_.py           # Identificador de paquete modular
│   ├── producto.py           # Clase base para productos del menú
│   ├── bebida.py             # Clase hija (especialización de Producto)
│   └── cliente.py            # Clase representante de clientes registrados
│
├── servicios/                # Capa de lógica de negocio y administración
│   ├── _init_.py           # Identificador de paquete modular
│   └── restaurante.py        # Servicio controlador de colecciones y validaciones
│
├── main.py                   # Interfaz de usuario (Consola) y punto de arranque
└── README.md                 # Documentación del proyecto