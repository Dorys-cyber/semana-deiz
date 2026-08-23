class Usuario:
    """Representa un usuario del sistema (se mantiene en memoria)."""

    def __init__(self, id_usuario: int, nombre: str, rol: str) -> None:
        self.id_usuario: int = id_usuario
        self.nombre: str = nombre
        self.rol: str = rol

    def __str__(self) -> str:
        return f"Usuario [{self.id_usuario}]: {self.nombre} ({self.rol})"