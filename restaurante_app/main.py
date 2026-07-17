from modelos.bebida import Bebida
from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def mostrar_menu() -> None:
    """Muestra las opciones principales del sistema."""
    print()
    print("========================================")
    print("        SISTEMA DE RESTAURANTE")
    print("========================================")
    print("1. Registrar producto")
    print("2. Registrar bebida")
    print("3. Registrar cliente")
    print("----------------------------------------")
    print("4. Listar productos")
    print("5. Listar clientes")
    print("----------------------------------------")
    print("6. Salir")

def solicitar_texto(mensaje: str) -> str:
    return input(mensaje).strip()


def solicitar_precio() -> float:
    texto_precio = input("Precio: ").strip()
    try:
        return float(texto_precio)
    except ValueError as error:
        raise ValueError("El precio debe ser un numero valido.") from error

def registrar_producto(restaurante: Restaurante) -> None:
    try:
        producto = Producto(
            codigo=solicitar_texto("Codigo: "),
            nombre=solicitar_texto("Nombre: "),
            categoria=solicitar_texto("Categoria: "),
            precio=solicitar_precio(),
        )
    except ValueError as error:
        print(f"Datos invalidos: {error}")
        return
    if restaurante.registrar_producto(producto):
        print("Producto registrado exitosamente.")
    else:
        print("Error: Ya existe un producto con el mismo codigo.")

def registrar_bebida(restaurante: Restaurante) -> None:
    """Solicita datos y registra una bebida como producto."""
    print("\nRegistro de bebida")
    try:
        bebida = Bebida(
            codigo=solicitar_texto("Codigo: "),
            nombre=solicitar_texto("Nombre: "),
            categoria=solicitar_texto("Categoria: "),
            precio=solicitar_precio(),
            tamano=solicitar_texto("Tamano: "),
            tipo_envase=solicitar_texto("Tipo de envase: "),
        )
    except ValueError as error:
        print(f"Datos invalidos: {error}")
        return

    if restaurante.registrar_producto(bebida):
        print("Bebida registrada correctamente.")
    else:
        print("El codigo ya se encuentra registrado.")



def main() -> None:
   restaurante = Restaurante()
   while True:
        mostrar_menu()
        opcion = solicitar_texto("Seleccione una opcion: ")

        if opcion == "1":
            registrar_producto(restaurante)
        elif opcion == "2":
            registrar_bebida(restaurante)
        elif opcion == "3":
            registrar_cliente(restaurante)
        elif opcion == "4":
            listar_productos(restaurante)
        elif opcion == "5":
            listar_clientes(restaurante)
        elif opcion == "6":
            print("Gracias por utilizar el sistema. Hasta pronto.")
            break
        else:
            print("Opcion invalida. Intente nuevamente.")


if __name__ == "__main__":
    main()
