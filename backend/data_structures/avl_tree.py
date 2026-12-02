"""
Árbol AVL — Árbol Binario de Búsqueda Auto-Balanceado
=====================================================
Catálogo de productos ordenado por NOMBRE (comparación alfabética).
Complejidades: Inserción O(log n), Búsqueda O(log n), Eliminación O(log n)
"""

from .avl_node import AVLNode
from typing import Optional


class AVLTree:
    """Árbol AVL auto-balanceado."""

    def __init__(self):
        self.root: Optional[AVLNode] = None
        self._size: int = 0

    # ── Auxiliares ──

    def _get_height(self, node: Optional[AVLNode]) -> int:
        """Altura del nodo. O(1)"""
        return 0 if node is None else node.height

    def _get_balance(self, node: Optional[AVLNode]) -> int:
        """Factor de balance = altura(izq) - altura(der). O(1)"""
        if node is None:
            return 0
        return self._get_height(node.left) - self._get_height(node.right)

    def _update_height(self, node: AVLNode) -> None:
        """Actualiza altura basándose en hijos. O(1)"""
        node.height = 1 + max(self._get_height(node.left), self._get_height(node.right))

    # ── Rotaciones O(1) ──

    def _rotate_right(self, z: AVLNode) -> AVLNode:
        """Rotación simple derecha (caso LL)."""
        y = z.left
        t3 = y.right
        y.right = z
        z.left = t3
        self._update_height(z)
        self._update_height(y)
        return y

    def _rotate_left(self, z: AVLNode) -> AVLNode:
        """Rotación simple izquierda (caso RR)."""
        y = z.right
        t2 = y.left
        y.left = z
        z.right = t2
        self._update_height(z)
        self._update_height(y)
        return y

    # ── Inserción O(log n) ──

    def insert(self, key: str, data: dict) -> None:
        """Inserta un producto en el árbol. O(log n)"""
        self.root = self._insert_rec(self.root, key.lower(), data)
        self._size += 1

    def _insert_rec(self, node: Optional[AVLNode], key: str, data: dict) -> AVLNode:
        if node is None:
            return AVLNode(key, data)
        if key < node.key:
            node.left = self._insert_rec(node.left, key, data)
        elif key > node.key:
            node.right = self._insert_rec(node.right, key, data)
        else:
            node.data = data
            self._size -= 1
            return node

        self._update_height(node)
        balance = self._get_balance(node)

        # LL
        if balance > 1 and key < node.left.key:
            return self._rotate_right(node)
        # RR
        if balance < -1 and key > node.right.key:
            return self._rotate_left(node)
        # LR
        if balance > 1 and key > node.left.key:
            node.left = self._rotate_left(node.left)
            return self._rotate_right(node)
        # RL
        if balance < -1 and key < node.right.key:
            node.right = self._rotate_right(node.right)
            return self._rotate_left(node)

        return node

    # ── Eliminación O(log n) ──

    def delete(self, key: str) -> bool:
        """Elimina un producto del árbol. O(log n)"""
        key = key.lower()
        if self.search(key) is None:
            return False
        self.root = self._delete_rec(self.root, key)
        self._size -= 1
        return True

    def _delete_rec(self, node: Optional[AVLNode], key: str) -> Optional[AVLNode]:
        if node is None:
            return None
        if key < node.key:
            node.left = self._delete_rec(node.left, key)
        elif key > node.key:
            node.right = self._delete_rec(node.right, key)
        else:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            successor = self._get_min_node(node.right)
            node.key = successor.key
            node.data = successor.data
            node.right = self._delete_rec(node.right, successor.key)

        self._update_height(node)
        balance = self._get_balance(node)

        if balance > 1 and self._get_balance(node.left) >= 0:
            return self._rotate_right(node)
        if balance > 1 and self._get_balance(node.left) < 0:
            node.left = self._rotate_left(node.left)
            return self._rotate_right(node)
        if balance < -1 and self._get_balance(node.right) <= 0:
            return self._rotate_left(node)
        if balance < -1 and self._get_balance(node.right) > 0:
            node.right = self._rotate_right(node.right)
            return self._rotate_left(node)

        return node

    def _get_min_node(self, node: AVLNode) -> AVLNode:
        """Nodo con clave mínima del subárbol. O(log n)"""
        current = node
        while current.left is not None:
            current = current.left
        return current

    # ── Búsqueda O(log n) ──

    def search(self, key: str) -> Optional[dict]:
        """Busca producto por nombre. O(log n)"""
        node = self._search_rec(self.root, key.lower())
        return node.data if node else None

    def _search_rec(self, node: Optional[AVLNode], key: str) -> Optional[AVLNode]:
        if node is None:
            return None
        if key == node.key:
            return node
        elif key < node.key:
            return self._search_rec(node.left, key)
        else:
            return self._search_rec(node.right, key)

    def search_partial(self, partial_key: str) -> list:
        """Búsqueda parcial por nombre (contiene texto). O(n)"""
        results = []
        self._search_partial_rec(self.root, partial_key.lower(), results)
        return results

    def _search_partial_rec(self, node: Optional[AVLNode], partial: str, results: list) -> None:
        if node is None:
            return
        self._search_partial_rec(node.left, partial, results)
        if partial in node.key:
            results.append(node.data)
        self._search_partial_rec(node.right, partial, results)

    # ── Recorridos O(n) ──

    def in_order(self) -> list:
        """Recorrido in-order: catálogo ordenado A→Z. O(n)"""
        result = []
        self._in_order_rec(self.root, result)
        return result

    def _in_order_rec(self, node: Optional[AVLNode], result: list) -> None:
        if node is None:
            return
        self._in_order_rec(node.left, result)
        result.append(node.data)
        self._in_order_rec(node.right, result)

    def pre_order(self) -> list:
        """Recorrido pre-order. O(n)"""
        result = []
        self._pre_order_rec(self.root, result)
        return result

    def _pre_order_rec(self, node: Optional[AVLNode], result: list) -> None:
        if node is None:
            return
        result.append(node.data)
        self._pre_order_rec(node.left, result)
        self._pre_order_rec(node.right, result)

    def post_order(self) -> list:
        """Recorrido post-order. O(n)"""
        result = []
        self._post_order_rec(self.root, result)
        return result

    def _post_order_rec(self, node: Optional[AVLNode], result: list) -> None:
        if node is None:
            return
        self._post_order_rec(node.left, result)
        self._post_order_rec(node.right, result)
        result.append(node.data)

    # ── Rango O(log n + k) ──

    def range_search(self, min_key: str, max_key: str) -> list:
        """Busca productos en rango alfabético. O(log n + k)"""
        result = []
        self._range_rec(self.root, min_key.lower(), max_key.lower(), result)
        return result

    def _range_rec(self, node: Optional[AVLNode], min_k: str, max_k: str, result: list) -> None:
        if node is None:
            return
        if node.key > min_k:
            self._range_rec(node.left, min_k, max_k, result)
        if min_k <= node.key <= max_k:
            result.append(node.data)
        if node.key < max_k:
            self._range_rec(node.right, min_k, max_k, result)

    # ── Utilidades ──

    def get_min(self) -> Optional[dict]:
        if self.root is None:
            return None
        return self._get_min_node(self.root).data

    def get_max(self) -> Optional[dict]:
        if self.root is None:
            return None
        current = self.root
        while current.right is not None:
            current = current.right
        return current.data

    def get_height(self) -> int:
        return self._get_height(self.root)

    def get_size(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self.root is None

    def get_tree_info(self) -> dict:
        """Info del árbol para panel admin."""
        return {
            "altura": self.get_height(),
            "total_nodos": self._size,
            "balance_raiz": self._get_balance(self.root),
            "esta_vacio": self.is_empty(),
            "producto_min": self.get_min(),
            "producto_max": self.get_max(),
        }

    def get_tree_structure(self) -> Optional[dict]:
        """Estructura JSON del árbol para visualización frontend."""
        return self._get_structure_rec(self.root)

    def _get_structure_rec(self, node: Optional[AVLNode]) -> Optional[dict]:
        if node is None:
            return None
        return {
            "key": node.key,
            "data": node.data,
            "height": node.height,
            "balance": self._get_balance(node),
            "left": self._get_structure_rec(node.left),
            "right": self._get_structure_rec(node.right),
        }

    def clear(self) -> None:
        """Vacía el árbol. O(1)"""
        self.root = None
        self._size = 0
