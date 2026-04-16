# =============================================================
#  model/categoria.py
#  CAPA: Modelo (M en MVC)
#  Responsabilidad: Representa la entidad Categoria en Python.
#                   NO sabe nada de la base de datos ni de la vista.
# =============================================================
#
#  ┌─────────────────────────────────────────────┐
#  │  PATRÓN MVC - ¿Qué hace el MODELO?          │
#  │  El Modelo es la "realidad" del sistema.    │
#  │  Encapsula los datos y las reglas de        │
#  │  negocio. No imprime nada, no conecta a     │
#  │  la BD directamente: solo representa datos. │
#  └─────────────────────────────────────────────┘


class Categoria:
    """
    Representa una categoría de productos en el inventario.

    Atributos:
        id          (int)  : Identificador único (viene de la BD).
        nombre      (str)  : Nombre de la categoría (ej: 'Electrónica').
        descripcion (str)  : Descripción breve.
        activa      (bool) : True si la categoría está activa.
    """

    def __init__(self, nombre: str, descripcion: str = "Sin descripción",
                 activa: bool = True, id: int = None):
        """
        Constructor de Categoria.

        Args:
            nombre      : Nombre de la categoría (obligatorio).
            descripcion : Texto descriptivo (opcional).
            activa      : Estado de la categoría (por defecto True).
            id          : Se asigna automáticamente desde la BD (None al crear).
        """
        self.id = id
        self.nombre = nombre
        self.descripcion = descripcion
        self.activa = activa

    def __str__(self) -> str:
        """Representación legible para print() — equivale a toString() en Java."""
        estado = "Activa" if self.activa else "Inactiva"
        return f"[{self.id}] {self.nombre} ({estado}) - {self.descripcion}"

    def __repr__(self) -> str:
        return f"Categoria(id={self.id}, nombre='{self.nombre}')"
