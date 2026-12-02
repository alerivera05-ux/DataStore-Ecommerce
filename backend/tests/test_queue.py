"""
Tests de la Cola Dinámica
=========================
Verifica principio FIFO, enqueue, dequeue, peek.
Ejecutar: pytest tests/test_queue.py -v
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from data_structures import DynamicQueue


def test_enqueue_dequeue_fifo():
    """Test: Principio FIFO — primero en entrar, primero en salir"""
    queue = DynamicQueue()
    queue.enqueue({"id": 1, "nombre": "Pedido 1"})
    queue.enqueue({"id": 2, "nombre": "Pedido 2"})
    queue.enqueue({"id": 3, "nombre": "Pedido 3"})

    assert queue.dequeue()["id"] == 1
    assert queue.dequeue()["id"] == 2
    assert queue.dequeue()["id"] == 3


def test_peek():
    """Test: Peek retorna el siguiente sin remover O(1)"""
    queue = DynamicQueue()
    queue.enqueue({"id": 1})
    queue.enqueue({"id": 2})

    assert queue.peek()["id"] == 1
    assert queue.size() == 2  # No se removió


def test_empty_queue():
    """Test: Cola vacía"""
    queue = DynamicQueue()
    assert queue.is_empty() is True
    assert queue.dequeue() is None
    assert queue.peek() is None
    assert queue.size() == 0


def test_size():
    """Test: Tamaño se actualiza correctamente O(1)"""
    queue = DynamicQueue()
    assert queue.size() == 0

    queue.enqueue({"id": 1})
    assert queue.size() == 1

    queue.enqueue({"id": 2})
    assert queue.size() == 2

    queue.dequeue()
    assert queue.size() == 1


def test_to_list():
    """Test: Convertir cola a lista sin modificar O(n)"""
    queue = DynamicQueue()
    queue.enqueue({"id": 1})
    queue.enqueue({"id": 2})
    queue.enqueue({"id": 3})

    items = queue.to_list()
    assert len(items) == 3
    assert items[0]["id"] == 1
    assert items[2]["id"] == 3
    assert queue.size() == 3  # Cola no modificada


def test_clear():
    """Test: Vaciar la cola"""
    queue = DynamicQueue()
    queue.enqueue({"id": 1})
    queue.enqueue({"id": 2})
    queue.clear()

    assert queue.is_empty() is True
    assert queue.size() == 0


def test_single_element():
    """Test: Cola con un solo elemento"""
    queue = DynamicQueue()
    queue.enqueue({"id": 1})

    assert queue.peek()["id"] == 1
    assert queue.dequeue()["id"] == 1
    assert queue.is_empty() is True


def test_info():
    """Test: Info de la cola para panel admin"""
    queue = DynamicQueue()
    queue.enqueue({"id": 1, "nombre": "Pedido"})

    info = queue.get_info()
    assert info["total_pendientes"] == 1
    assert info["esta_vacia"] is False
    assert info["siguiente_pedido"]["id"] == 1
