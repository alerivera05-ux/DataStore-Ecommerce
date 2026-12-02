"""
Cola Dinámica con Nodos Enlazados (FIFO)
=========================================
Administración de pedidos pendientes.
Principio FIFO: primero en entrar, primero en salir.
Complejidades: enqueue O(1), dequeue O(1), peek O(1)
"""

from typing import Optional


class QueueNode:
    """Nodo individual de la cola enlazada."""

    def __init__(self, data: dict):
        self.data: dict = data
        self.next: Optional['QueueNode'] = None

    def __repr__(self) -> str:
        return f"QueueNode(data={self.data.get('id', 'N/A')})"


class DynamicQueue:
    """
    Cola dinámica implementada con nodos enlazados.

    Mantiene punteros al frente (front) y final (rear) de la cola
    para garantizar operaciones O(1).
    """

    def __init__(self):
        """Inicializa una cola vacía."""
        self._front: Optional[QueueNode] = None
        self._rear: Optional[QueueNode] = None
        self._size: int = 0

    # ── Enqueue O(1) ──

    def enqueue(self, data: dict) -> None:
        """
        Agrega un pedido al final de la cola.

        Complejidad: O(1)

        Args:
            data: Diccionario con los datos del pedido.
        """
        new_node = QueueNode(data)

        if self._rear is None:
            # Cola vacía: el nuevo nodo es frente y final
            self._front = new_node
            self._rear = new_node
        else:
            # Agregar al final
            self._rear.next = new_node
            self._rear = new_node

        self._size += 1

    # ── Dequeue O(1) ──

    def dequeue(self) -> Optional[dict]:
        """
        Remueve y retorna el pedido del frente de la cola.

        Complejidad: O(1)

        Returns:
            Datos del pedido removido, None si la cola está vacía.
        """
        if self._front is None:
            return None

        data = self._front.data
        self._front = self._front.next

        if self._front is None:
            # La cola quedó vacía
            self._rear = None

        self._size -= 1
        return data

    # ── Peek O(1) ──

    def peek(self) -> Optional[dict]:
        """
        Retorna el pedido del frente sin removerlo.

        Complejidad: O(1)

        Returns:
            Datos del siguiente pedido a procesar, None si la cola está vacía.
        """
        if self._front is None:
            return None
        return self._front.data

    # ── Utilidades ──

    def is_empty(self) -> bool:
        """Verifica si la cola está vacía. O(1)"""
        return self._front is None

    def size(self) -> int:
        """Retorna la cantidad de elementos. O(1)"""
        return self._size

    def to_list(self) -> list:
        """
        Convierte la cola a una lista (sin modificar la cola).

        Complejidad: O(n)

        Returns:
            Lista con todos los pedidos en orden FIFO.
        """
        result = []
        current = self._front
        while current is not None:
            result.append(current.data)
            current = current.next
        return result

    def get_info(self) -> dict:
        """Info de la cola para panel admin."""
        return {
            "total_pendientes": self._size,
            "esta_vacia": self.is_empty(),
            "siguiente_pedido": self.peek(),
        }

    def clear(self) -> None:
        """Vacía la cola. O(1)"""
        self._front = None
        self._rear = None
        self._size = 0
