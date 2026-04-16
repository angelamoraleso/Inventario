# =============================================================
#  controller/inventario_controller.py
#  CAPA: Controlador (C en MVC)
#  Responsabilidad: Orquesta la Vista y los DAOs.
#                   Recibe eventos, pide datos a la BD, los envía a la Vista.
# =============================================================
#
#  ┌──────────────────────────────────────────────────────────┐
#  │  PATRÓN MVC - ¿Qué hace el CONTROLADOR?                 │
#  │                                                          │
#  │   VISTA ──(datos brutos)──► CONTROLADOR                 │
#  │   CONTROLADOR ──(objeto)──► DAO (BD)                    │
#  │   DAO ──(resultado)──► CONTROLADOR                      │
#  │   CONTROLADOR ──(datos limpios)──► VISTA                │
#  │                                                          │
#  │  El controlador es el "director de orquesta".           │
#  │  Nunca escribe SQL. Nunca hace print directamente.      │
#  └──────────────────────────────────────────────────────────┘

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from model.categoria import Categoria
from model.producto import Producto
from db.categoria_dao import CategoriaDAO
from db.producto_dao import ProductoDAO
from view.inventario_view import InventarioView


class InventarioController:
    """
    Controlador principal del sistema de inventario.
    Coordina vista, modelos y acceso a datos.
    """

    def __init__(self):
        """
        Inyección de dependencias: el controlador recibe (o crea)
        sus colaboradores. Esto facilita el testing y la flexibilidad.
        """
        self.view = InventarioView()
        self.categoria_dao = CategoriaDAO()
        self.producto_dao = ProductoDAO()

    # ── BUCLE PRINCIPAL ───────────────────────────────────────

    def iniciar(self):
        """
        Punto de entrada del sistema.
        Ejecuta el bucle principal del menú.
        """
        while True:
            opcion = self.view.mostrar_menu_principal()

            if opcion == "1":
                self._menu_categorias()
            elif opcion == "2":
                self._menu_productos()
            elif opcion == "0":
                self.view.despedida()
                break
            else:
                self.view.mostrar_error("Opción inválida. Intenta de nuevo.")

    # ── SUBMENÚ CATEGORÍAS ────────────────────────────────────

    def _menu_categorias(self):
        """Gestiona el submenú de categorías."""
        while True:
            opcion = self.view.mostrar_menu_categorias()

            if opcion == "1":
                self._listar_categorias()
            elif opcion == "2":
                self._crear_categoria()
            elif opcion == "3":
                self._actualizar_categoria()
            elif opcion == "4":
                self._eliminar_categoria()
            elif opcion == "0":
                break
            else:
                self.view.mostrar_error("Opción inválida.")

    def _listar_categorias(self):
        """Recupera y muestra todas las categorías."""
        categorias = self.categoria_dao.obtener_todos()
        self.view.mostrar_categorias(categorias)

    def _crear_categoria(self):
        """Flujo completo para crear una categoría."""
        datos = self.view.pedir_datos_categoria()
        if not datos["nombre"]:
            self.view.mostrar_error("El nombre no puede estar vacío.")
            return

        nueva = Categoria(
            nombre=datos["nombre"],
            descripcion=datos["descripcion"],
            activa=datos["activa"]
        )
        self.categoria_dao.crear(nueva)

    def _actualizar_categoria(self):
        """
        Flujo: buscar por ID → mostrar → pedir nuevos datos → actualizar.

        ✏️ EJERCICIO D: Completa este método.
        Pasos:
          1. Pedir el ID con self.view.pedir_id("categoría a actualizar")
          2. Buscar con self.categoria_dao.obtener_por_id(id)
          3. Si no existe, mostrar error y retornar
          4. Pedir nuevos datos con self.view.pedir_datos_categoria()
          5. Asignar los nuevos datos al objeto encontrado
          6. Llamar a self.categoria_dao.actualizar(categoria)
        """
        # ── TU CÓDIGO AQUÍ ───────────────────────────────────────────
        id_cat = self.view.pedir_id("categoría a actualizar")
        if id_cat == -1:
            return
        categoria = self.categoria_dao.obtener_por_id(id_cat)
        if not categoria:
            self.view.mostrar_error(f"No existe categoría con id={id_cat}")
            return
        datos = self.view.pedir_datos_categoria()
        categoria.nombre = datos["nombre"]
        categoria.descripcion = datos["descripcion"]
        categoria.activa = datos["activa"]
        self.categoria_dao.actualizar(categoria)
        # ─────────────────────────────────────────────────────────────

    def _eliminar_categoria(self):
        """Flujo para eliminar una categoría por ID."""
        self._listar_categorias()
        id_cat = self.view.pedir_id("categoría a eliminar")
        if id_cat == -1:
            return
        confirmacion = input(f"  ¿Confirmar eliminación de id={id_cat}? (s/n): ")
        if confirmacion.lower() == "s":
            self.categoria_dao.eliminar(id_cat)

    # ── SUBMENÚ PRODUCTOS ─────────────────────────────────────

    def _menu_productos(self):
        """Gestiona el submenú de productos."""
        while True:
            opcion = self.view.mostrar_menu_productos()

            if opcion == "1":
                self._listar_productos()
            elif opcion == "2":
                self._crear_producto()
            elif opcion == "3":
                self._actualizar_producto()
            elif opcion == "4":
                self._eliminar_producto()
            elif opcion == "5":
                self._filtrar_por_categoria()
            elif opcion == "0":
                break
            else:
                self.view.mostrar_error("Opción inválida.")

    def _listar_productos(self):
        """Recupera y muestra todos los productos."""
        productos = self.producto_dao.obtener_todos()
        self.view.mostrar_productos(productos)

    def _crear_producto(self):
        """Flujo para crear un nuevo producto."""
        categorias = self.categoria_dao.obtener_todos()
        if not categorias:
            self.view.mostrar_error("No hay categorías. Crea una primero.")
            return

        datos = self.view.pedir_datos_producto(categorias)
        if not datos:
            return

        nuevo = Producto(
            nombre=datos["nombre"],
            descripcion=datos["descripcion"],
            precio=datos["precio"],
            cantidad=datos["cantidad"],
            categoria_id=datos["categoria_id"]
        )
        self.producto_dao.crear(nuevo)

    def _actualizar_producto(self):
        """
        ✏️ EJERCICIO E: Implementa el flujo de actualización de producto.
        Es análogo a _actualizar_categoria() pero usando ProductoDAO
        y los datos que retorna view.pedir_datos_producto().
        """
        # ── TU CÓDIGO AQUÍ ───────────────────────────────────────────
        self._listar_productos()
        id_prod = self.view.pedir_id("producto a actualizar")
        if id_prod == -1:
            return
        producto = self.producto_dao.obtener_por_id(id_prod)
        if not producto:
            self.view.mostrar_error(f"No existe producto con id={id_prod}")
            return
        categorias = self.categoria_dao.obtener_todos()
        datos = self.view.pedir_datos_producto(categorias)
        if not datos:
            return
        producto.nombre = datos["nombre"]
        producto.descripcion = datos["descripcion"]
        producto.precio = datos["precio"]
        producto.cantidad = datos["cantidad"]
        producto.categoria_id = datos["categoria_id"]
        self.producto_dao.actualizar(producto)
        # ─────────────────────────────────────────────────────────────

    def _eliminar_producto(self):
        """Flujo para eliminar un producto por ID."""
        self._listar_productos()
        id_prod = self.view.pedir_id("producto a eliminar")
        if id_prod == -1:
            return
        confirmacion = input(f"  ¿Confirmar eliminación de id={id_prod}? (s/n): ")
        if confirmacion.lower() == "s":
            self.producto_dao.eliminar(id_prod)

    def _filtrar_por_categoria(self):
        """Muestra productos filtrados por categoría."""
        self._listar_categorias()
        id_cat = self.view.pedir_id("categoría")
        if id_cat == -1:
            return
        productos = self.producto_dao.obtener_por_categoria(id_cat)
        self.view.mostrar_productos(productos)
