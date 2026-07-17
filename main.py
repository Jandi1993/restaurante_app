from servicios.restaurante import Restaurante
from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import Cliente

def menu() -> None:
    # Se inicializa el servicio encargado de la lógica del negocio
    servicio_restaurante = Restaurante()

    while True:
        print("\n=======================================")
        print("        SISTEMA DE RESTAURANTE        ")
        print("=======================================")
        print("1. Registrar producto")
        print("2. Registrar bebida")
        print("3. Registrar cliente")
        print("---------------------------------------")
        print("4. Listar productos")
        print("5. Listar clientes")
        print("---------------------------------------")
        print("6. Salir")
        
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            print("\n--- REGISTRAR PRODUCTO ---")
            codigo = input("Código: ").strip()
            nombre = input("Nombre: ").strip()
            categoria = input("Categoría: ").strip()
            try:
                precio = float(input("Precio: ").strip())
                nuevo_producto = Producto(codigo, nombre, categoria, precio)
                if servicio_restaurante.registrar_producto(nuevo_producto):
                    print("¡Producto registrado con éxito!")
                else:
                    print("Error: El código ya se encuentra registrado.")
            except ValueError:
                print("Error: El precio debe ser un valor numérico.")

        elif opcion == "2":
            print("\n--- REGISTRAR BEBIDA ---")
            codigo = input("Código: ").strip()
            nombre = input("Nombre: ").strip()
            categoria = input("Categoría: ").strip()
            try:
                precio = float(input("Precio: ").strip())
                tamano = input("Tamaño (ej. 500ml, 1L): ").strip()
                tipo_envase = input("Tipo de envase (ej. Plástico, Vidrio): ").strip()
                
                nueva_bebida = Bebida(codigo, nombre, categoria, precio, tamano, tipo_envase)
                if servicio_restaurante.registrar_producto(nueva_bebida):
                    print("¡Bebida registrada con éxito!")
                else:
                    print("Error: El código ya se encuentra registrado.")
            except ValueError:
                print("Error: El precio debe ser un valor numérico.")

        elif opcion == "3":
            print("\n--- REGISTRAR CLIENTE ---")
            identificacion = input("Identificación (Cédula/RUC): ").strip()
            nombre = input("Nombre completo: ").strip()
            correo = input("Correo electrónico: ").strip()
            
            nuevo_cliente = Cliente(identificacion, nombre, correo)
            if servicio_restaurante.registrar_cliente(nuevo_cliente):
                print("¡Cliente registrado con éxito!")
            else:
                print("Error: La identificación ya se encuentra registrada.")

        elif opcion == "4":
            servicio_restaurante.listar_productos()

        elif opcion == "5":
            servicio_restaurante.listar_clientes()

        elif opcion == "6":
            print("Saliendo del sistema. ¡Hasta luego!")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

if __name__ == "__main__":
    menu()