from typing import Dict, Any
class Producto:
    """Representa un producto del menú del restaurante."""

    def __init__(self, id_producto: int, nombre: str, precio: float, categoria: str) -> None:
        self._validar_datos(id_producto, nombre, precio, categoria)
        self.id_producto: int = id_producto
        self.nombre: str = nombre
        self.precio: float = precio
        self.categoria: str = categoria

    def _validar_datos(self, id_producto: int, nombre: str, precio: float, categoria: str) -> None:
        if not isinstance(id_producto, int) or id_producto <= 0:
            raise ValueError("El ID del producto debe ser un entero positivo.")
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("El nombre del producto no puede estar vacío.")
        if not isinstance(precio, (int, float)) or precio <= 0:
            raise ValueError("El precio debe ser un número positivo mayor a 0.")
        if not isinstance(categoria, str) or not categoria.strip():
            raise ValueError("La categoría no puede estar vacía.")

    def to_dict(self) -> Dict[str, Any]:
        """Convierte la entidad Producto a un diccionario serializable para JSON."""
        return {
            "id_producto": self.id_producto,
            "nombre": self.nombre,
            "precio": self.precio,
            "categoria": self.categoria
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Producto":
        """Reconstruye una instancia de Producto a partir de un diccionario."""
        try:
            return cls(
                id_producto=int(data["id_producto"]),
                nombre=str(data["nombre"]),
                precio=float(data["precio"]),
                categoria=str(data["categoria"])
            )
        except KeyError as e:
            raise KeyError(f"Falta la clave requerida en los datos del producto: {e}")
        except (ValueError, TypeError) as e:
            raise ValueError(f"Formato o tipo de dato inválido al reconstruir Producto: {e}")

    def __str__(self) -> str:
        return f"[{self.id_producto}] {self.nombre} - ${self.precio:.2f} ({self.categoria})"