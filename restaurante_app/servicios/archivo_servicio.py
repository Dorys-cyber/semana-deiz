import json
import os
from typing import List
from modelos.producto import Producto


class ArchivoServicio:
    """Encargado de la persistencia de productos en formato JSON."""

    def __init__(self, ruta_archivo: str = "datos/productos.json") -> None:
        self.ruta_archivo: str = ruta_archivo
        self._asegurar_directorio()

    def _asegurar_directorio(self) -> None:
        """Crea el directorio de datos si no existe."""
        directorio = os.path.dirname(self.ruta_archivo)
        if directorio and not os.path.exists(directorio):
            os.makedirs(directorio, exist_ok=True)

    def cargar_productos(self) -> List[Producto]:
        """Carga y reconstruye los objetos Producto desde el archivo JSON."""
        if not os.path.exists(self.ruta_archivo):
            return []

        try:
            with open(self.ruta_archivo, "r", encoding="utf-8") as archivo:
                datos = json.load(archivo)
                productos = []
                for registro in datos:
                    try:
                        producto = Producto.from_dict(registro)
                        productos.append(producto)
                    except (KeyError, ValueError) as e:
                        print(f"[Advertencia] Registro inválido ignorado: {e}")
                return productos
        except FileNotFoundError:
            return []
        except json.JSONDecodeError:
            print(f"[Error] El archivo '{self.ruta_archivo}' contiene un JSON inválido.")
            return []
        except PermissionError:
            print(f"[Error de Permisos] No se puede leer '{self.ruta_archivo}'.")
            return []
        except Exception as e:
            print(f"[Error Inesperado] Ocurrió un problema al leer: {e}")
            return []

    def guardar_productos(self, productos: List[Producto]) -> bool:
        """Convierte los objetos Producto a diccionarios y los guarda en el archivo JSON."""
        try:
            self._asegurar_directorio()
            lista_diccionarios = [p.to_dict() for p in productos]
            with open(self.ruta_archivo, "w", encoding="utf-8") as archivo:
                json.dump(lista_diccionarios, archivo, ensure_ascii=False, indent=4)
            return True
        except PermissionError:
            print(f"\n[Error de Permisos] No se tienen permisos para escribir en '{self.ruta_archivo}'.")
            return False
        except Exception as e:
            print(f"\n[Error de Escritura] Ocurrió un error inesperado al guardar: {e}")
            return False