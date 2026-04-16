# =============================================================
#  view/inventario_view.py
#  CAPA: Vista (V en MVC)
#  Responsabilidad: TODO lo que el usuario VE y lo que ESCRIBE.
#                   No tiene lógica de negocio. No toca la BD.
# =============================================================
#
#  ┌──────────────────────────────────────────────────────┐
#  │  PATRÓN MVC - ¿Qué hace la VISTA?                   │
#  │  La Vista muestra datos al usuario y recolecta       │
#  │  sus entradas. Nunca calcula ni valida el negocio.  │
#  │  Si mañana cambias de consola a interfaz web,       │
#  │  solo cambias esta capa. El resto no se toca.       │
#  └──────────────────────────────────────────────────────┘


class InventarioView:
    """
    Vista de consola para el sistema de inventario.
    Todos los métodos son de solo presentación o captura de input.
    """

    # ── MENÚS ─────────────────────────────────────────────────

    def mostrar_menu_principal(self) -> str:
        """Muestra el menú principal y retorna la opción elegida."""
        print("\n" + "=" * 50)
        print("   🏪  SISTEMA DE INVENTARIO - MVC")
        print("=" * 50)
        print("  1. Gestionar Categorías")
        print("  2. Gestionar Productos")
        print("  0. Salir")
        print("=" * 50)
        return input("  Selecciona una opción: ").strip()

    def mostrar_menu_categorias(self) -> str:
        """Muestra el submenú de categorías."""
        print("\n--- CATEGORÍAS ---")
        print("  1. Ver todas las categorías")
        print("  2. Crear nueva categoría")
        print("  3. Actualizar categoría")
        print("  4. Eliminar categoría")
        print("  0. Volver al menú principal")
        return input("  Opción: ").strip()

    def mostrar_menu_productos(self) -> str:
        """Muestra el submenú de productos."""
        print("\n--- PRODUCTOS ---")
        print("  1. Ver todos los productos")
        print("  2. Crear nuevo producto")
        print("  3. Actualizar producto")
        print("  4. Eliminar producto")
        print("  5. Filtrar por categoría")
        print("  0. Volver al menú principal")
        return input("  Opción: ").strip()

    # ── MOSTRAR LISTAS ────────────────────────────────────────

    def mostrar_categorias(self, categorias: list):
        """
        Muestra una lista de categorías en formato tabla.

        Args:
            categorias: lista de objetos Categoria.
        """
        if not categorias:
            print("\n  ⚠️  No hay categorías registradas.")
            return

        print(f"\n{'ID':<5} {'NOMBRE':<20} {'ESTADO':<10} {'DESCRIPCIÓN'}")
        print("-" * 65)
        for cat in categorias:
            estado = "Activa" if cat.activa else "Inactiva"
            # ✏️ EJERCICIO A: imprime aquí los datos de cada categoría
            # con el mismo formato de columnas que el encabezado
            # Pista: usa f-string con alineación (:<N>)
            # ── TU CÓDIGO AQUÍ ───────────────────────────────────────
            print(f"{cat.id:<5} {cat.nombre:<20} {estado:<10} {cat.descripcion}")
            # ─────────────────────────────────────────────────────────
        print("-" * 65)
        print(f"  Total: {len(categorias)} categoría(s)")

    def mostrar_productos(self, productos: list):
        """Muestra una lista de productos en formato tabla."""
        if not productos:
            print("\n  ⚠️  No hay productos registrados.")
            return

        print(f"\n{'ID':<5} {'NOMBRE':<25} {'PRECIO':>12} {'STOCK':>8} {'CATEGORÍA':<20}")
        print("-" * 75)
        for p in productos:
            agotado = " ⚠️" if p.esta_agotado() else ""
            # ✏️ EJERCICIO B: imprime aquí los datos de cada producto.
            # El precio debe mostrarse con formato de miles: ${p.precio:,.0f}
            # ── TU CÓDIGO AQUÍ ───────────────────────────────────────
            print(f"{p.id:<5} {p.nombre:<25} ${p.precio:>11,.0f} {str(p.cantidad)+agotado:>8} {p.categoria or '':<20}")
            # ─────────────────────────────────────────────────────────
        print("-" * 75)
        print(f"  Total: {len(productos)} producto(s)")

    # ── FORMULARIOS DE ENTRADA ────────────────────────────────

    def pedir_datos_categoria(self) -> dict:
        """
        Solicita al usuario los datos para crear/actualizar una categoría.

        Returns:
            dict con claves: nombre, descripcion, activa.
        """
        print("\n  -- Ingresa los datos de la categoría --")
        nombre = input("  Nombre: ").strip()
        descripcion = input("  Descripción (Enter para omitir): ").strip()
        activa_input = input("  ¿Activa? (s/n, default s): ").strip().lower()

        return {
            "nombre": nombre,
            "descripcion": descripcion if descripcion else "Sin descripción",
            "activa": activa_input != "n"  # True a menos que escriban 'n'
        }

    def pedir_datos_producto(self, categorias: list) -> dict:
        """
        Solicita los datos para crear/actualizar un producto.
        Muestra las categorías disponibles para elegir.

        Args:
            categorias: lista de objetos Categoria para mostrar opciones.
        Returns:
            dict con los datos del producto, o None si se cancela.
        """
        print("\n  -- Ingresa los datos del producto --")

        # Mostrar categorías disponibles
        print("\n  Categorías disponibles:")
        for cat in categorias:
            print(f"    [{cat.id}] {cat.nombre}")

        nombre = input("\n  Nombre del producto: ").strip()

        # ✏️ EJERCICIO C: pide también descripcion, precio, cantidad
        # y categoria_id usando input(). Usa try/except para validar
        # que precio y cantidad sean números válidos.
        # ── TU CÓDIGO AQUÍ ──────────────────────────────────────────
        descripcion = input("  Descripción: ").strip() or "Sin descripción"
        try:
            precio = float(input("  Precio: ").strip())
            cantidad = int(input("  Cantidad en stock: ").strip())
            categoria_id = int(input("  ID de categoría: ").strip())
        except ValueError:
            print("  ❌ Precio, cantidad y categoría deben ser números.")
            return None
        # ─────────────────────────────────────────────────────────────

        return {
            "nombre": nombre,
            "descripcion": descripcion,
            "precio": precio,
            "cantidad": cantidad,
            "categoria_id": categoria_id
        }

    def pedir_id(self, entidad: str = "registro") -> int:
        """
        Pide un ID numérico al usuario.

        Args:
            entidad: nombre de lo que se busca (para el mensaje).
        Returns:
            int con el ID, o -1 si el input no es válido.
        """
        try:
            return int(input(f"  ID del {entidad}: ").strip())
        except ValueError:
            print("  ❌ El ID debe ser un número entero.")
            return -1

    # ── MENSAJES DE ESTADO ────────────────────────────────────

    def mostrar_mensaje(self, mensaje: str):
        """Imprime un mensaje informativo."""
        print(f"\n  {mensaje}")

    def mostrar_error(self, mensaje: str):
        """Imprime un mensaje de error."""
        print(f"\n  ❌ Error: {mensaje}")

    def despedida(self):
        """Mensaje de cierre del sistema."""
        print("\n  👋 Sistema cerrado. ¡Hasta luego!\n")
