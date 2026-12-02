"""
Tests del Árbol AVL
===================
Verifica inserción, eliminación, búsqueda, rotaciones y balanceo.
Ejecutar: pytest tests/test_avl.py -v
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from data_structures import AVLTree


def test_insert_and_search():
    """Test: Inserción y búsqueda O(log n)"""
    tree = AVLTree()
    tree.insert("manzana", {"id": 1, "nombre": "Manzana", "precio": 5.0})
    tree.insert("banana", {"id": 2, "nombre": "Banana", "precio": 3.0})
    tree.insert("cereza", {"id": 3, "nombre": "Cereza", "precio": 8.0})

    assert tree.search("manzana") is not None
    assert tree.search("banana")["precio"] == 3.0
    assert tree.search("naranja") is None
    assert tree.get_size() == 3


def test_in_order_traversal():
    """Test: Recorrido in-order retorna elementos ordenados A→Z"""
    tree = AVLTree()
    tree.insert("cereza", {"nombre": "Cereza"})
    tree.insert("manzana", {"nombre": "Manzana"})
    tree.insert("banana", {"nombre": "Banana"})
    tree.insert("aguacate", {"nombre": "Aguacate"})

    result = tree.in_order()
    names = [p["nombre"] for p in result]
    assert names == ["Aguacate", "Banana", "Cereza", "Manzana"]


def test_delete():
    """Test: Eliminación con re-balanceo O(log n)"""
    tree = AVLTree()
    tree.insert("a", {"nombre": "A"})
    tree.insert("b", {"nombre": "B"})
    tree.insert("c", {"nombre": "C"})

    assert tree.delete("b") is True
    assert tree.search("b") is None
    assert tree.get_size() == 2
    assert tree.delete("z") is False


def test_balance_after_insert():
    """Test: El árbol se mantiene balanceado después de inserciones"""
    tree = AVLTree()
    # Insertar en orden ascendente (forzaría desbalanceo sin AVL)
    for i, name in enumerate(["a", "b", "c", "d", "e", "f", "g"]):
        tree.insert(name, {"id": i, "nombre": name})

    # En un AVL con 7 nodos, la altura debe ser 3
    assert tree.get_height() <= 4
    # El balance de la raíz debe estar entre -1 y 1
    assert -1 <= tree.get_tree_info()["balance_raiz"] <= 1


def test_rotations():
    """Test: Las 4 rotaciones producen árboles balanceados"""
    # LL rotation
    tree = AVLTree()
    tree.insert("c", {"nombre": "C"})
    tree.insert("b", {"nombre": "B"})
    tree.insert("a", {"nombre": "A"})
    assert tree.get_height() == 2

    # RR rotation
    tree = AVLTree()
    tree.insert("a", {"nombre": "A"})
    tree.insert("b", {"nombre": "B"})
    tree.insert("c", {"nombre": "C"})
    assert tree.get_height() == 2

    # LR rotation
    tree = AVLTree()
    tree.insert("c", {"nombre": "C"})
    tree.insert("a", {"nombre": "A"})
    tree.insert("b", {"nombre": "B"})
    assert tree.get_height() == 2

    # RL rotation
    tree = AVLTree()
    tree.insert("a", {"nombre": "A"})
    tree.insert("c", {"nombre": "C"})
    tree.insert("b", {"nombre": "B"})
    assert tree.get_height() == 2


def test_max_depth_limit():
    """Test: REQ-02 NF — Profundidad no supera 20 niveles para N elementos"""
    tree = AVLTree()
    # Insertar 1000 productos
    for i in range(1000):
        tree.insert(f"producto_{i:04d}", {"id": i, "nombre": f"Producto {i}"})

    # log2(1000) ≈ 10, un AVL debería tener altura ≤ 1.44 * log2(1000) ≈ 15
    assert tree.get_height() <= 20, f"Altura {tree.get_height()} excede 20 niveles"


def test_range_search():
    """Test: Búsqueda por rango alfabético O(log n + k)"""
    tree = AVLTree()
    tree.insert("banana", {"nombre": "Banana"})
    tree.insert("cereza", {"nombre": "Cereza"})
    tree.insert("durazno", {"nombre": "Durazno"})
    tree.insert("manzana", {"nombre": "Manzana"})
    tree.insert("aguacate", {"nombre": "Aguacate"})

    result = tree.range_search("b", "d")
    names = [p["nombre"] for p in result]
    assert "Banana" in names
    assert "Cereza" in names
    assert "Manzana" not in names


def test_partial_search():
    """Test: Búsqueda parcial por nombre O(n)"""
    tree = AVLTree()
    tree.insert("laptop lenovo", {"nombre": "Laptop Lenovo"})
    tree.insert("laptop hp", {"nombre": "Laptop HP"})
    tree.insert("mouse logitech", {"nombre": "Mouse Logitech"})

    result = tree.search_partial("laptop")
    assert len(result) == 2


def test_tree_structure():
    """Test: Estructura JSON para visualización"""
    tree = AVLTree()
    tree.insert("b", {"nombre": "B"})
    tree.insert("a", {"nombre": "A"})
    tree.insert("c", {"nombre": "C"})

    structure = tree.get_tree_structure()
    assert structure is not None
    assert structure["key"] == "b"
    assert structure["left"]["key"] == "a"
    assert structure["right"]["key"] == "c"
