from servicios.restaurante import Restaurante
from servicios.archivo_servicio import ArchivoServicio
from modelos.producto import Producto


def mostrar_menu() -> None:
    print("\n" + "=" * 40)
    print("      SISTEMA DE GESTIÓN RESTAURANTE")
    print("=" * 40)
    print("1. Listar productos")
    print("2. Registrar nuevo producto")
    print("3. Buscar producto por ID")
    print("4. Actualizar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print("=" * 40)


def leer_entero(mensaje: str) -> int:
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Entrada inválida. Ingrese un número entero.")


def leer_flotante(mensaje: str) -> float:
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Entrada inválida. Ingrese un número decimal válido.")


def main() -> None:
    archivo_servicio = ArchivoServicio()
    restaurante = Restaurante()

    # Carga inicial de datos recuperados desde JSON
    productos_cargados = archivo_servicio.cargar_productos()
    restaurante.cargar_productos_iniciales(productos_cargados)

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            productos = restaurante.obtener_productos()
            if not productos:
                print("\nNo hay productos registrados en el sistema.")
            else:
                print("\n--- LISTA DE PRODUCTOS ---")
                for prod in productos:
                    print(prod)

        elif opcion == "2":
            print("\n--- REGISTRAR PRODUCTO ---")
            id_p = leer_entero("Ingrese ID del producto: ")
            nombre = input("Ingrese nombre del producto: ").strip()
            precio = leer_flotante("Ingrese precio ($): ")
            categoria = input("Ingrese categoría: ").strip()

            try:
                nuevo_prod = Producto(id_p, nombre, precio, categoria)
                if restaurante.registrar_producto(nuevo_prod):
                    if archivo_servicio.guardar_productos(restaurante.obtener_productos()):
                        print("\n¡Producto registrado y guardado en JSON exitosamente!")
            except ValueError as e:
                print(f"\n[Error de Validación] {e}")

        elif opcion == "3":
            print("\n--- BUSCAR PRODUCTO ---")
            id_p = leer_entero("Ingrese ID a buscar: ")
            prod = restaurante.buscar_por_id(id_p)
            if prod:
                print(f"\nProducto encontrado: {prod}")
            else:
                print(f"\nNo existe un producto con el ID {id_p}.")

        elif opcion == "4":
            print("\n--- ACTUALIZAR PRODUCTO ---")
            id_p = leer_entero("Ingrese ID del producto a actualizar: ")
            if restaurante.buscar_por_id(id_p) is None:
                print(f"\nNo existe un producto con el ID {id_p}.")
                continue

            nombre = input("Ingrese nuevo nombre: ").strip()
            precio = leer_flotante("Ingrese nuevo precio ($): ")
            categoria = input("Ingrese nueva categoría: ").strip()

            try:
                if restaurante.actualizar_producto(id_p, nombre, precio, categoria):
                    if archivo_servicio.guardar_productos(restaurante.obtener_productos()):
                        print("\n¡Producto actualizado y guardado en JSON correctamente!")
            except ValueError as e:
                print(f"\n[Error de Validación] {e}")

        elif opcion == "5":
            print("\n--- ELIMINAR PRODUCTO ---")
            id_p = leer_entero("Ingrese ID del producto a eliminar: ")
            if restaurante.eliminar_producto(id_p):
                if archivo_servicio.guardar_productos(restaurante.obtener_productos()):
                    print("\n¡Producto eliminado y archivo JSON actualizado!")

        elif opcion == "6":
            print("\nSaliendo del sistema. ¡Hasta pronto!")
            break
        else:
            print("\nOpción inválida. Intente de nuevo.")


if __name__ == "__main__":
    main()