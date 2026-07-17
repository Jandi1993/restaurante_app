from typing import List
from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self) -> None:
        # Se almacena Productos y Bebidas en la misma colección (Cumple OCP y LSP)
        self._productos: List[Producto] = []
        self._clientes: List[Cliente] = []

    def registrar_producto(self, producto: Producto) -> bool:
        # Validación de código único
        for p in self._productos:
            if p.codigo == producto.codigo:
                return False
        self._productos.append(producto)
        return True

    def registrar_cliente(self, cliente: Cliente) -> bool:
        # Validación de identificación única
        for c in self._clientes:
            if c.identificacion == cliente.identificacion:
                return False
        self._clientes.append(cliente)
        return True

    def listar_productos(self) -> None:
        if not self._productos:
            print("No hay productos ni bebidas registrados.")
            return
        
        # Se aplica Polimorfismo recorriendo la lista base sin preguntar el tipo concreto de objeto
        print("\n--- LISTA DE PRODUCTOS Y BEBIDAS ---")
        for producto in self._productos:
            producto.mostrar_informacion()

    def listar_clientes(self) -> None:
        if not self._clientes:
            print("No hay clientes registrados.")
            return

        print("\n--- LISTA DE CLIENTES ---")
        for cliente in self._clientes:
            cliente.mostrar_informacion()