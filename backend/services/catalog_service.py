"""
Servicio de Catálogo — Usa el Árbol AVL
========================================
Carga productos de MySQL → Árbol AVL en memoria.
Todas las operaciones CRUD pasan por el árbol.
"""

from data_structures import AVLTree
from config.database import execute_query, execute_insert, execute_update


class CatalogService:
    """Gestión del catálogo de productos usando Árbol AVL."""

    def __init__(self):
        self.tree = AVLTree()
        self._load_from_db()

    def _load_from_db(self) -> None:
        """Carga todos los productos activos de MySQL al árbol AVL."""
        self.tree.clear()
        rows = execute_query("SELECT * FROM productos WHERE activo = TRUE ORDER BY id")
        for row in rows:
            # Convertir Decimal a float para serialización JSON
            product = {
                "id": row["id"],
                "nombre": row["nombre"],
                "descripcion": row["descripcion"] or "",
                "precio": float(row["precio"]),
                "stock": row["stock"],
                "categoria": row["categoria"] or "General",
                "imagen_url": row["imagen_url"] or "",
                "created_at": str(row["created_at"]) if row.get("created_at") else None,
            }
            self.tree.insert(row["nombre"], product)

    def reload(self) -> None:
        """Recarga el árbol desde la BD."""
        self._load_from_db()

    def get_all_sorted(self) -> list:
        """Retorna todos los productos ordenados A→Z (in-order). O(n)"""
        return self.tree.in_order()

    def get_pre_order(self) -> list:
        """Retorna productos en pre-order. O(n)"""
        return self.tree.pre_order()

    def get_post_order(self) -> list:
        """Retorna productos en post-order. O(n)"""
        return self.tree.post_order()

    def search_by_name(self, name: str) -> dict | None:
        """Busca producto exacto por nombre. O(log n)"""
        return self.tree.search(name)

    def search_partial(self, query: str) -> list:
        """Búsqueda parcial por nombre. O(n)"""
        return self.tree.search_partial(query)

    def search_by_range(self, min_name: str, max_name: str) -> list:
        """Busca en rango alfabético. O(log n + k)"""
        return self.tree.range_search(min_name, max_name)

    def add_product(self, data: dict) -> dict:
        """Agrega producto a BD y al árbol. O(log n)"""
        product_id = execute_insert(
            """INSERT INTO productos (nombre, descripcion, precio, stock, categoria, imagen_url)
               VALUES (%s, %s, %s, %s, %s, %s)""",
            (data["nombre"], data.get("descripcion", ""),
             data["precio"], data.get("stock", 0),
             data.get("categoria", "General"), data.get("imagen_url", ""))
        )
        product = {**data, "id": product_id}
        self.tree.insert(data["nombre"], product)
        return product

    def update_product(self, product_id: int, data: dict) -> dict | None:
        """Actualiza producto en BD y recarga el árbol."""
        # Obtener producto actual
        rows = execute_query("SELECT * FROM productos WHERE id = %s", (product_id,))
        if not rows:
            return None

        old = rows[0]
        new_name = data.get("nombre", old["nombre"])
        new_desc = data.get("descripcion", old["descripcion"])
        new_price = data.get("precio", old["precio"])
        new_stock = data.get("stock", old["stock"])
        new_cat = data.get("categoria", old["categoria"])
        new_img = data.get("imagen_url", old["imagen_url"])

        execute_update(
            """UPDATE productos SET nombre=%s, descripcion=%s, precio=%s,
               stock=%s, categoria=%s, imagen_url=%s WHERE id=%s""",
            (new_name, new_desc, new_price, new_stock, new_cat, new_img, product_id)
        )

        # Reconstruir árbol (el nombre pudo cambiar, afecta la clave)
        self._load_from_db()

        return self.tree.search(new_name)

    def delete_product(self, product_id: int) -> bool:
        """Elimina producto (borrado lógico en BD, elimina del árbol)."""
        rows = execute_query("SELECT nombre FROM productos WHERE id = %s", (product_id,))
        if not rows:
            return False

        execute_update("UPDATE productos SET activo = FALSE WHERE id = %s", (product_id,))
        self.tree.delete(rows[0]["nombre"])
        return True

    def get_tree_info(self) -> dict:
        """Info del árbol para panel admin."""
        return self.tree.get_tree_info()

    def get_tree_structure(self) -> dict | None:
        """Estructura del árbol para visualización."""
        return self.tree.get_tree_structure()

    def get_product_by_id(self, product_id: int) -> dict | None:
        """Busca producto por ID (consulta a BD). O(1) en BD."""
        rows = execute_query(
            "SELECT * FROM productos WHERE id = %s AND activo = TRUE", (product_id,)
        )
        if not rows:
            return None
        row = rows[0]
        return {
            "id": row["id"],
            "nombre": row["nombre"],
            "descripcion": row["descripcion"] or "",
            "precio": float(row["precio"]),
            "stock": row["stock"],
            "categoria": row["categoria"] or "General",
            "imagen_url": row["imagen_url"] or "",
        }
