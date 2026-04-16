# =============================================================
#  model/producto.py
#  CAPA: Modelo (M en MVC)
#  Responsabilidad: Representa la entidad Producto con FK a Categoria.
# =============================================================


class Producto:
    """
    Representa un producto del inventario.

    Atributos:
        id           (int)   : Identificador único (viene de la BD).
        nombre       (str)   : Nombre del producto.
        descripcion  (str)   : Descripción breve.
        precio       (float) : Precio unitario (>= 0).
        cantidad     (int)   : Unidades en stock (>= 0).
        categoria_id (int)   : FK que referencia a categorias.id.
        categoria    (str)   : Nombre de la categoría (para mostrar en vista).
    """

    def __init__(self, nombre: str, precio: float, cantidad: int,
                 categoria_id: int, descripcion: str = "Sin descripción",
                 id: int = None, categoria: str = None):
        """
        Constructor de Producto.

        ┌─────────────────────────────────────────────────────┐
        │  VALIDACIÓN EN EL MODELO                            │
        │  El modelo es responsable de garantizar que los     │
        │  datos sean coherentes. Si precio < 0 o cantidad    │
        │  < 0, no tiene sentido en el negocio.               │
        └─────────────────────────────────────────────────────┘
        """
        self.id = id
        self.nombre = nombre
        self.descripcion = descripcion
        self.categoria_id = categoria_id
        self.categoria = categoria  # Solo para mostrar en vista (no se persiste aquí)

        # Validaciones de negocio
        self.precio = max(0.0, float(precio))      # precio mínimo: 0
        self.cantidad = max(0, int(cantidad))       # cantidad mínima: 0

    def esta_agotado(self) -> bool:
        """Retorna True si no hay unidades en stock."""
        return self.cantidad == 0

    def valor_total_stock(self) -> float:
        """Calcula el valor total del inventario para este producto."""
        return self.precio * self.cantidad

    def __str__(self) -> str:
        """Representación legible para print()."""
        cat = self.categoria if self.categoria else f"(cat_id={self.categoria_id})"
        agotado = " ⚠️ AGOTADO" if self.esta_agotado() else ""
        return (f"[{self.id}] {self.nombre} | "
                f"${self.precio:,.0f} | "
                f"Stock: {self.cantidad}{agotado} | "
                f"Categoría: {cat}")

    def __repr__(self) -> str:
        return f"Producto(id={self.id}, nombre='{self.nombre}', precio={self.precio})"
