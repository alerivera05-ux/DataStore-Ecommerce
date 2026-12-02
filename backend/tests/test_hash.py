"""
Tests de la Tabla Hash
======================
Verifica inserción, búsqueda, colisiones, resize y borrado.
Ejecutar: pytest tests/test_hash.py -v
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from data_structures.hash_table import HashTable


def test_insert_and_search():
    """Test: Inserción y búsqueda O(1) amortizado"""
    ht = HashTable()
    ht.insert("user@test.com", {"nombre": "Test User", "email": "user@test.com"})

    result = ht.search("user@test.com")
    assert result is not None
    assert result["nombre"] == "Test User"
    assert ht.search("noexiste@test.com") is None


def test_collision_handling():
    """Test: Manejo de colisiones con linear probing"""
    ht = HashTable(capacity=4)  # Capacidad pequeña para forzar colisiones
    ht.insert("a@test.com", {"nombre": "A"})
    ht.insert("b@test.com", {"nombre": "B"})
    ht.insert("c@test.com", {"nombre": "C"})

    assert ht.search("a@test.com")["nombre"] == "A"
    assert ht.search("b@test.com")["nombre"] == "B"
    assert ht.search("c@test.com")["nombre"] == "C"


def test_delete():
    """Test: Borrado lógico O(1)"""
    ht = HashTable()
    ht.insert("user@test.com", {"nombre": "User"})
    assert ht.delete("user@test.com") is True
    assert ht.search("user@test.com") is None
    assert ht.delete("noexiste@test.com") is False


def test_resize():
    """Test: Resize automático cuando load_factor > 0.75"""
    ht = HashTable(capacity=4)
    initial_cap = ht._capacity

    for i in range(10):
        ht.insert(f"user{i}@test.com", {"nombre": f"User {i}"})

    assert ht._capacity > initial_cap
    # Verificar que todos los elementos siguen accesibles
    for i in range(10):
        assert ht.search(f"user{i}@test.com") is not None


def test_load_factor():
    """Test: Load factor se calcula correctamente"""
    ht = HashTable(capacity=16)
    assert ht.get_load_factor() == 0.0

    for i in range(8):
        ht.insert(f"user{i}@test.com", {"nombre": f"User {i}"})

    assert ht.get_load_factor() == 0.5


def test_contains():
    """Test: Verificación de existencia O(1)"""
    ht = HashTable()
    ht.insert("exists@test.com", {"nombre": "Exists"})
    assert ht.contains("exists@test.com") is True
    assert ht.contains("nope@test.com") is False


def test_get_all():
    """Test: Obtener todos los elementos"""
    ht = HashTable()
    ht.insert("a@test.com", {"nombre": "A"})
    ht.insert("b@test.com", {"nombre": "B"})

    all_items = ht.get_all()
    assert len(all_items) == 2


def test_update_existing():
    """Test: Actualizar valor de clave existente"""
    ht = HashTable()
    ht.insert("user@test.com", {"nombre": "Old"})
    ht.insert("user@test.com", {"nombre": "New"})

    assert ht.search("user@test.com")["nombre"] == "New"


def test_info():
    """Test: Información de la tabla hash"""
    ht = HashTable()
    ht.insert("user@test.com", {"nombre": "User"})

    info = ht.get_info()
    assert "capacidad" in info
    assert "elementos" in info
    assert "load_factor" in info
    assert "colisiones_totales" in info
