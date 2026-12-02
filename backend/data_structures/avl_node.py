"""
Nodo del Árbol AVL
==================
Cada nodo almacena una clave (nombre del producto) y los datos asociados.
Mantiene referencias a hijos izquierdo/derecho y la altura para el balanceo.

Complejidad espacial: O(1) por nodo
"""


class AVLNode:
    """
    Nodo individual del Árbol AVL.
    
    Attributes:
        key (str): Clave de ordenamiento (nombre del producto).
        data (dict): Datos del producto asociado al nodo.
        left (AVLNode | None): Hijo izquierdo.
        right (AVLNode | None): Hijo derecho.
        height (int): Altura del nodo en el árbol.
    """

    def __init__(self, key, data: dict):
        """
        Inicializa un nodo AVL.
        
        Args:
            key: Clave de ordenamiento.
            data: Diccionario con los datos del producto.
        """
        self.key = key
        self.data: dict = data
        self.left: 'AVLNode | None' = None
        self.right: 'AVLNode | None' = None
        self.height: int = 1  # Un nodo nuevo siempre tiene altura 1

    def __repr__(self) -> str:
        return f"AVLNode(key='{self.key}', height={self.height})"

    def __str__(self) -> str:
        return f"[{self.key}] -> {self.data.get('nombre', 'N/A')}"
