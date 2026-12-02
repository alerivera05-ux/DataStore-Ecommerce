import os
import pymysql
from pymysql.cursors import DictCursor

def get_db_connection():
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

def fix_encoding():
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # Obtener todos los productos
            cursor.execute("SELECT id, nombre, descripcion, categoria FROM productos")
            products = cursor.fetchall()
            
            for p in products:
                # Corregir cada campo
                # La lógica es: si el texto fue mal interpretado, re-codificarlo
                # Ã³ -> ó, etc.
                
                fixed_name = p['nombre'].encode('latin1').decode('utf8') if p['nombre'] else p['nombre']
                fixed_desc = p['descripcion'].encode('latin1').decode('utf8') if p['descripcion'] else p['descripcion']
                fixed_cat = p['categoria'].encode('latin1').decode('utf8') if p['categoria'] else p['categoria']
                
                if fixed_name != p['nombre'] or fixed_desc != p['descripcion'] or fixed_cat != p['categoria']:
                    print(f"Fixing ID {p['id']}: {p['nombre']} -> {fixed_name}")
                    cursor.execute(
                        "UPDATE productos SET nombre=%s, descripcion=%s, categoria=%s WHERE id=%s",
                        (fixed_name, fixed_desc, fixed_cat, p['id'])
                    )
            
            print("Encoding fix completed.")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    fix_encoding()
