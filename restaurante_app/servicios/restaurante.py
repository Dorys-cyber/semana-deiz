from typing import List, Optional
from modelos.producto import Producto


class Restaurante:  # <-- La 'R' debe ser mayúscula
    """Administra la colección de productos y la lógica de negocio del sistema."""

    def __init__(self) -> None:
        self._productos: List[Producto] = []

    def cargar_productos_iniciales(self, productos: List[Producto]) -> None:
        self._productos = productos

    def obtener_productos(self) -> List[Producto]:
        return list(self._productos)

    def buscar_por_id(self, id_producto: int) -> Optional[Producto]:
        for prod in self._productos:
            if prod.id_producto == id_producto:
                return prod
        return None

    def registrar_producto(self, producto: Producto) -> bool:
        if self.buscar_por_id(producto.id_producto) is not None:
            print(f"\n[Error] Ya existe un producto registrado con el ID {producto.id_producto}.")
            return False
        self._productos.append(producto)
        return True

    def actualizar_producto(self, id_producto: int, nombre: str, precio: float, categoria: str) -> bool:
        producto = self.buscar_por_id(id_producto)
        if not producto:
            print(f"\n[Error] No se encontró ningún producto con el ID {id_producto}.")
            return False
        
        temp_producto = Producto(id_producto, nombre, precio, categoria)
        producto.nombre = temp_producto.nombre
        producto.precio = temp_producto.precio
        producto.categoria = temp_producto.categoria
        return True

    def eliminar_producto(self, id_producto: int) -> bool:
        producto = self.buscar_por_id(id_producto)
        if not producto:
            print(f"\n[Error] No se encontró ningún producto con el ID {id_producto}.")
            return False
        self._productos.remove(producto)
        return True