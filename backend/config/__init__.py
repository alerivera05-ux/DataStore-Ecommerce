"""
Configuración de Base de Datos
==============================
Conexión a MySQL usando PyMySQL.
"""

import os
import pymysql
from pymysql.cursors import DictCursor


def get_db_connection():
    """
    Crea y retorna una conexión a MySQL.

    Returns:
        Conexión PyMySQL con cursor tipo diccionario.
    """
    return pymysql.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", 3306)),
        user=os.getenv("DB_USER", "ecommerce_user"),
        password=os.getenv("DB_PASSWORD", "ecommerce_pass"),
        database=os.getenv("DB_NAME", "ecommerce_ed2"),
        charset="utf8mb4",
        cursorclass=DictCursor,
        autocommit=True,
    )


def execute_query(query: str, params: tuple = None) -> list:
    """Ejecuta un SELECT y retorna los resultados."""
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(query, params)
            return cursor.fetchall()
    finally:
        conn.close()


def execute_insert(query: str, params: tuple = None) -> int:
    """Ejecuta un INSERT y retorna el ID insertado."""
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(query, params)
            return cursor.lastrowid
    finally:
        conn.close()


def execute_update(query: str, params: tuple = None) -> int:
    """Ejecuta un UPDATE/DELETE y retorna filas afectadas."""
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(query, params)
            return cursor.rowcount
    finally:
        conn.close()
