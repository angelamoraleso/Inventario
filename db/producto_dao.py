# =============================================================
#  db/producto_dao.py
#  CAPA: Acceso a datos
#  Responsabilidad: CRUD completo para la tabla 'productos'.
#                   Incluye JOIN con categorias para mostrar nombre.
# =============================================================

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from db.conexion import obtener_conexion, cerrar_conexion
from model.producto import Producto


class ProductoDAO:
    """
    DAO para la tabla 'productos'.
    Nota: los métodos de lectura hacen JOIN con 'categorias'
    para traer el nombre de categoría en un solo viaje a la BD.
    """

    # ── SQL reutilizable (constante de clase) ──────────────────
    _SQL_BASE = """
        SELECT p.id, p.nombre, p.descripcion, p.precio,
               p.cantidad, p.categoria_id, c.nombre AS categoria
        FROM productos p
        JOIN categorias c ON p.categoria_id = c.id
    """

    def _fila_a_producto(self, fila: dict) -> Producto:
        """
        Método privado: convierte una fila de BD (dict) en Producto.
        Centraliza la conversión para no repetir código.
        """
        return Producto(
            id=fila["id"],
            nombre=fila["nombre"],
            descripcion=fila["descripcion"],
            precio=float(fila["precio"]),
            cantidad=int(fila["cantidad"]),
            categoria_id=fila["categoria_id"],
            categoria=fila["categoria"]
        )

    # ── CREATE ────────────────────────────────────────────────
    def crear(self, producto: Producto) -> bool:
        """
        Inserta un nuevo producto en la BD.

        ┌────────────────────────────────────────────────────────┐
        │  FK EN ACCIÓN: categoria_id debe existir en categorias │
        │  Si no existe, MariaDB rechaza el INSERT automáticamente│
        │  Esto se llama "integridad referencial".                │
        └────────────────────────────────────────────────────────┘
        """
        conexion = obtener_conexion()
        if not conexion:
            return False

        try:
            cursor = conexion.cursor()
            sql = """
                INSERT INTO productos (nombre, descripcion, precio, cantidad, categoria_id)
                VALUES (%s, %s, %s, %s, %s)
            """
            valores = (producto.nombre, producto.descripcion,
                       producto.precio, producto.cantidad, producto.categoria_id)
            cursor.execute(sql, valores)
            conexion.commit()
            producto.id = cursor.lastrowid
            print(f"✅ Producto creado con id={producto.id}")
            return True
        except Exception as e:
            conexion.rollback()
            print(f"❌ Error al crear producto: {e}")
            return False
        finally:
            cerrar_conexion(conexion)

    # ── READ (todos) ──────────────────────────────────────────
    def obtener_todos(self) -> list:
        """Recupera todos los productos con su categoría (JOIN)."""
        conexion = obtener_conexion()
        if not conexion:
            return []

        try:
            cursor = conexion.cursor(dictionary=True)
            cursor.execute(self._SQL_BASE + " ORDER BY p.nombre")
            return [self._fila_a_producto(f) for f in cursor.fetchall()]
        except Exception as e:
            print(f"❌ Error al consultar productos: {e}")
            return []
        finally:
            cerrar_conexion(conexion)

    # ── READ (por id) ─────────────────────────────────────────
    def obtener_por_id(self, id: int):
        """Busca un producto por su ID."""
        conexion = obtener_conexion()
        if not conexion:
            return None

        try:
            cursor = conexion.cursor(dictionary=True)
            cursor.execute(self._SQL_BASE + " WHERE p.id = %s", (id,))
            fila = cursor.fetchone()
            return self._fila_a_producto(fila) if fila else None
        except Exception as e:
            print(f"❌ Error al buscar producto: {e}")
            return None
        finally:
            cerrar_conexion(conexion)

    # ── READ (por categoría) ───────────────────────────────────
    def obtener_por_categoria(self, categoria_id: int) -> list:
        """Recupera todos los productos de una categoría específica."""
        conexion = obtener_conexion()
        if not conexion:
            return []

        try:
            cursor = conexion.cursor(dictionary=True)
            cursor.execute(
                self._SQL_BASE + " WHERE p.categoria_id = %s ORDER BY p.nombre",
                (categoria_id,)
            )
            return [self._fila_a_producto(f) for f in cursor.fetchall()]
        except Exception as e:
            print(f"❌ Error al filtrar por categoría: {e}")
            return []
        finally:
            cerrar_conexion(conexion)

    # ── UPDATE ────────────────────────────────────────────────
    def actualizar(self, producto: Producto) -> bool:
        """Actualiza todos los campos de un producto existente."""
        conexion = obtener_conexion()
        if not conexion:
            return False

        try:
            cursor = conexion.cursor()
            sql = """
                UPDATE productos
                SET nombre = %s, descripcion = %s, precio = %s,
                    cantidad = %s, categoria_id = %s
                WHERE id = %s
            """
            valores = (producto.nombre, producto.descripcion, producto.precio,
                       producto.cantidad, producto.categoria_id, producto.id)
            cursor.execute(sql, valores)
            conexion.commit()
            actualizado = cursor.rowcount > 0
            if actualizado:
                print(f"✅ Producto id={producto.id} actualizado.")
            else:
                print(f"⚠️  No se encontró producto con id={producto.id}")
            return actualizado
        except Exception as e:
            conexion.rollback()
            print(f"❌ Error al actualizar producto: {e}")
            return False
        finally:
            cerrar_conexion(conexion)

    # ── DELETE ────────────────────────────────────────────────
    def eliminar(self, id: int) -> bool:
        """Elimina un producto por su ID."""
        conexion = obtener_conexion()
        if not conexion:
            return False

        try:
            cursor = conexion.cursor()
            cursor.execute("DELETE FROM productos WHERE id = %s", (id,))
            conexion.commit()
            eliminado = cursor.rowcount > 0
            if eliminado:
                print(f"✅ Producto id={id} eliminado.")
            else:
                print(f"⚠️  No se encontró producto con id={id}")
            return eliminado
        except Exception as e:
            conexion.rollback()
            print(f"❌ Error al eliminar producto: {e}")
            return False
        finally:
            cerrar_conexion(conexion)
