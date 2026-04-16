# =============================================================
#  db/conexion.py
#  CAPA: Infraestructura / Acceso a datos
#  Responsabilidad: Gestionar la conexión a MariaDB.
#                   Solo esta capa "sabe" que existe una BD.
# =============================================================
#
#  ┌──────────────────────────────────────────────────────┐
#  │  INSTALACIÓN DEL CONECTOR                            │
#  │  En Google Colab ejecuta en una celda:               │
#  │    !pip install mysql-connector-python               │
#  │  En tu máquina:                                      │
#  │    pip install mysql-connector-python                │
#  └──────────────────────────────────────────────────────┘

import mysql.connector
from mysql.connector import Error


# ── CONFIGURACIÓN DE CONEXIÓN ─────────────────────────────────
# Cambia estos valores según tu instalación de XAMPP/MariaDB
DB_CONFIG = {
    "host":     "localhost",   # Servidor (localhost = tu máquina)
    "port":     3307,          # Puerto por defecto de MariaDB/MySQL
    "user":     "root",        # Usuario (en XAMPP es 'root' sin contraseña)
    "password": "",            # Contraseña (en XAMPP por defecto está vacía)
    "database": "inventario_db",
    "charset":  "utf8mb4",
}


def obtener_conexion():
    """
    Crea y retorna una conexión activa a MariaDB.

    Returns:
        mysql.connector.connection.MySQLConnection | None

    ┌─────────────────────────────────────────────────────┐
    │  PATRÓN: Separación de responsabilidades            │
    │  Esta función es el ÚNICO punto del sistema que     │
    │  sabe cómo conectarse a la base de datos.           │
    │  El controlador y la vista jamás tocan esto.        │
    └─────────────────────────────────────────────────────┘
    """
    try:
        conexion = mysql.connector.connect(**DB_CONFIG)
        if conexion.is_connected():
            return conexion
    except Error as e:
        print(f"\n❌ Error al conectar con MariaDB: {e}")
        print("   Verifica que XAMPP esté corriendo y la BD exista.")
        return None


def cerrar_conexion(conexion):
    """
    Cierra la conexión si está abierta.

    Args:
        conexion: objeto de conexión a cerrar.
    """
    if conexion and conexion.is_connected():
        conexion.close()
