# =============================================================
#  db/categoria_dao.py
#  CAPA: Acceso a datos (DAO = Data Access Object)
#  Responsabilidad: CRUD completo para la tabla 'categorias'.
#                   Traduce entre objetos Python ↔ filas de BD.
# =============================================================
#
#  ┌──────────────────────────────────────────────────────┐
#  │  ¿QUÉ ES UN DAO?                                     │
#  │  Es una clase cuya única responsabilidad es hablar   │
#  │  con la base de datos para UNA entidad.              │
#  │  CategoriaDAO solo sabe de categorias.               │
#  │  ProductoDAO solo sabe de productos.                 │
#  │  El Controlador no escribe SQL: le pide al DAO.      │
#  └──────────────────────────────────────────────────────┘

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from db.conexion import obtener_conexion, cerrar_conexion
from model.categoria import Categoria


class CategoriaDAO:
    """
    DAO para la tabla 'categorias'.
    Métodos: crear, obtener_todos, obtener_por_id, actualizar, eliminar.
    """

    # ── CREATE ────────────────────────────────────────────────
    def crear(self, categoria: Categoria) -> bool:
        """
        Inserta una nueva categoría en la BD.

        Args:
            categoria: objeto Categoria a persistir.
        Returns:
            True si se insertó correctamente, False en caso de error.

        ┌─────────────────────────────────────────────────────┐
        │  SENTENCIA SQL: INSERT                              │
        │  Los %s son marcadores de posición (parámetros).   │
        │  NUNCA concatenes strings con datos del usuario:   │
        │  eso causa INYECCIÓN SQL (vulnerabilidad crítica).  │
        └─────────────────────────────────────────────────────┘
        """
        conexion = obtener_conexion()
        if not conexion:
            return False

        try:
            cursor = conexion.cursor()
            sql = """
                INSERT INTO categorias (nombre, descripcion, activa)
                VALUES (%s, %s, %s)
            """
            valores = (categoria.nombre, categoria.descripcion, categoria.activa)
            cursor.execute(sql, valores)
            conexion.commit()                      # Confirmar la transacción
            categoria.id = cursor.lastrowid        # Recuperar el ID generado por la BD
            print(f"✅ Categoría creada con id={categoria.id}")
            return True
        except Exception as e:
            conexion.rollback()                    # Revertir si hay error
            print(f"❌ Error al crear categoría: {e}")
            return False
        finally:
            cerrar_conexion(conexion)              # Siempre cerrar la conexión

    # ── READ (todos) ──────────────────────────────────────────
    def obtener_todos(self) -> list:
        """
        Recupera todas las categorías de la BD.

        Returns:
            Lista de objetos Categoria. Lista vacía si no hay datos.
        """
        conexion = obtener_conexion()
        if not conexion:
            return []

        try:
            cursor = conexion.cursor(dictionary=True)  # Retorna dicts en lugar de tuplas
            cursor.execute("SELECT * FROM categorias ORDER BY nombre")
            filas = cursor.fetchall()

            # Convertir cada fila (dict) en un objeto Categoria
            return [
                Categoria(
                    id=fila["id"],
                    nombre=fila["nombre"],
                    descripcion=fila["descripcion"],
                    activa=bool(fila["activa"])
                )
                for fila in filas
            ]
        except Exception as e:
            print(f"❌ Error al consultar categorías: {e}")
            return []
        finally:
            cerrar_conexion(conexion)

    # ── READ (por id) ─────────────────────────────────────────
    def obtener_por_id(self, id: int):
        """
        Busca una categoría por su ID primario.

        Args:
            id: identificador de la categoría.
        Returns:
            Objeto Categoria o None si no existe.
        """
        conexion = obtener_conexion()
        if not conexion:
            return None

        try:
            cursor = conexion.cursor(dictionary=True)
            cursor.execute("SELECT * FROM categorias WHERE id = %s", (id,))
            fila = cursor.fetchone()              # fetchone: solo 1 resultado

            if fila:
                return Categoria(
                    id=fila["id"],
                    nombre=fila["nombre"],
                    descripcion=fila["descripcion"],
                    activa=bool(fila["activa"])
                )
            return None                           # No existe
        except Exception as e:
            print(f"❌ Error al buscar categoría: {e}")
            return None
        finally:
            cerrar_conexion(conexion)

    # ── UPDATE ────────────────────────────────────────────────
    def actualizar(self, categoria: Categoria) -> bool:
        """
        Actualiza los datos de una categoría existente.

        Args:
            categoria: objeto Categoria con el id y los nuevos datos.
        Returns:
            True si se actualizó al menos 1 fila.
        """
        conexion = obtener_conexion()
        if not conexion:
            return False

        try:
            cursor = conexion.cursor()
            sql = """
                UPDATE categorias
                SET nombre = %s, descripcion = %s, activa = %s
                WHERE id = %s
            """
            valores = (categoria.nombre, categoria.descripcion,
                       categoria.activa, categoria.id)
            cursor.execute(sql, valores)
            conexion.commit()
            actualizado = cursor.rowcount > 0    # rowcount: filas afectadas
            if actualizado:
                print(f"✅ Categoría id={categoria.id} actualizada.")
            else:
                print(f"⚠️  No se encontró categoría con id={categoria.id}")
            return actualizado
        except Exception as e:
            conexion.rollback()
            print(f"❌ Error al actualizar categoría: {e}")
            return False
        finally:
            cerrar_conexion(conexion)

    # ── DELETE ────────────────────────────────────────────────
    def eliminar(self, id: int) -> bool:
        """
        Elimina una categoría por su ID.

        ⚠️  Si la categoría tiene productos asociados, MariaDB
            rechazará el borrado (RESTRICT en la FK). Esto protege
            la integridad referencial de la base de datos.

        Args:
            id: identificador de la categoría a eliminar.
        Returns:
            True si se eliminó correctamente.
        """
        conexion = obtener_conexion()
        if not conexion:
            return False

        try:
            cursor = conexion.cursor()
            cursor.execute("DELETE FROM categorias WHERE id = %s", (id,))
            conexion.commit()
            eliminado = cursor.rowcount > 0
            if eliminado:
                print(f"✅ Categoría id={id} eliminada.")
            else:
                print(f"⚠️  No se encontró categoría con id={id}")
            return eliminado
        except Exception as e:
            conexion.rollback()
            print(f"❌ Error al eliminar categoría: {e}")
            print("   (¿Tiene productos asociados? Elimínalos primero.)")
            return False
        finally:
            cerrar_conexion(conexion)
