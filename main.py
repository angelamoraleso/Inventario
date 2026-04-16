# =============================================================
#  main.py  —  Punto de entrada del sistema
#  CAPA: Infraestructura / Bootstrap
# =============================================================
#
#  ┌──────────────────────────────────────────────────────┐
#  │  ANTES DE EJECUTAR — CHECKLIST                       │
#  │  1. XAMPP corriendo con MySQL activo                 │
#  │  2. BD creada: ejecuta sql/setup_inventario.sql      │
#  │  3. Instala el conector:                             │
#  │     pip install mysql-connector-python               │
#  │     (o en Colab: !pip install mysql-connector-python)│
#  │  4. Ejecutar: python main.py                         │
#  └──────────────────────────────────────────────────────┘

import sys
import os

# Agrega el directorio actual al path para importaciones relativas
sys.path.insert(0, os.path.dirname(__file__))

from controller.inventario_controller import InventarioController


def main():
    """
    Punto de entrada principal.
    Crea el controlador e inicia la aplicación.
    """
    print("\n  Iniciando sistema de inventario...")
    controlador = InventarioController()
    controlador.iniciar()


if __name__ == "__main__":
    main()
