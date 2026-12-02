"""
Módulo de Estructuras de Datos
==============================
Implementaciones puras en Python de:
- Árbol AVL (Árbol Binario de Búsqueda Balanceado)
- Tabla Hash (con direccionamiento abierto)
- Cola Dinámica (FIFO con nodos enlazados)
"""

from .avl_tree import AVLTree
from .avl_node import AVLNode
from .hash_table import HashTable
from .dynamic_queue import DynamicQueue

__all__ = ["AVLTree", "AVLNode", "HashTable", "DynamicQueue"]
