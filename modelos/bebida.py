from modelos.producto import Producto

class Bebida(Producto):
    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float, tamano: str, tipo_envase: str) -> None:
        # Se aplica herencia para extender Producto
        super().__init__(codigo, nombre, categoria, precio)
        self.tamano: str = tamano
        self.tipo_envase: str = tipo_envase

    # Cumple con la Sustitución de Liskov (LSP) al reescribir manteniendo el comportamiento esperado
    def mostrar_informacion(self) -> None:
        print(f"[{self.codigo}] Bebida: {self.nombre} ({self.tamano} - {self.tipo_envase}) | Categoría: {self.categoria} | Precio: ${self.precio:.2f}")