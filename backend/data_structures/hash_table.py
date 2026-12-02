"""
Tabla Hash con Direccionamiento Abierto (Linear Probing)
========================================================
Gestión de usuarios y autenticación.
Complejidades: Inserción O(1) avg, Búsqueda O(1) avg, Eliminación O(1) avg
"""

import hashlib
from typing import Optional


class HashEntry:
    """Entrada individual de la tabla hash."""

    def __init__(self, key: str, value: dict):
        self.key: str = key
        self.value: dict = value
        self.is_deleted: bool = False  # Marca de borrado lógico

    def __repr__(self) -> str:
        return f"HashEntry(key='{self.key}', deleted={self.is_deleted})"


class HashTable:
    """
    Tabla Hash con direccionamiento abierto y linear probing.

    Usa una función hash djb2 modificada para dispersión.
    Redimensiona automáticamente cuando el load factor > 0.75.
    Las contraseñas se manejan externamente con bcrypt.
    """

    INITIAL_CAPACITY = 16
    LOAD_FACTOR_THRESHOLD = 0.75

    def __init__(self, capacity: int = INITIAL_CAPACITY):
        """
        Inicializa la tabla hash.

        Args:
            capacity: Capacidad inicial de la tabla.
        """
        self._capacity: int = capacity
        self._size: int = 0
        self._collisions: int = 0
        self._table: list[Optional[HashEntry]] = [None] * self._capacity

    # ── Función Hash ──

    def _hash_function(self, key: str) -> int:
        """
        Función hash djb2 modificada.

        Complejidad: O(k) donde k es la longitud de la clave.
        En la práctica se considera O(1) ya que k es acotado.

        Args:
            key: Clave a hashear (email del usuario).
        Returns:
            Índice en la tabla [0, capacity).
        """
        hash_value = 5381
        for char in key:
            hash_value = ((hash_value << 5) + hash_value) + ord(char)
        return hash_value % self._capacity

    # ── Inserción O(1) amortizado ──

    def insert(self, key: str, value: dict) -> bool:
        """
        Inserta un usuario en la tabla hash.

        Complejidad: O(1) amortizado (O(n) en el peor caso con resize).

        Args:
            key: Email del usuario (clave única).
            value: Diccionario con datos del usuario.
        Returns:
            True si se insertó, False si la clave ya existe.
        """
        # Verificar si necesita resize
        if (self._size + 1) / self._capacity > self.LOAD_FACTOR_THRESHOLD:
            self._resize()

        index = self._hash_function(key)
        original_index = index
        first_deleted = -1

        while True:
            entry = self._table[index]

            if entry is None:
                # Posición vacía: insertar aquí o en la primera posición borrada
                target = first_deleted if first_deleted != -1 else index
                self._table[target] = HashEntry(key, value)
                self._size += 1
                return True

            if entry.is_deleted:
                # Guardar primera posición borrada encontrada
                if first_deleted == -1:
                    first_deleted = index
            elif entry.key == key:
                # Clave ya existe: actualizar
                entry.value = value
                return False

            # Linear probing: avanzar al siguiente slot
            index = (index + 1) % self._capacity
            if index != original_index:
                self._collisions += 1
            else:
                # Tabla llena (no debería pasar con resize)
                break

        return False

    # ── Búsqueda O(1) amortizado ──

    def search(self, key: str) -> Optional[dict]:
        """
        Busca un usuario por email.

        Complejidad: O(1) amortizado.

        Args:
            key: Email del usuario a buscar.
        Returns:
            Datos del usuario si se encuentra, None si no.
        """
        index = self._find_index(key)
        if index is not None:
            return self._table[index].value
        return None

    def _find_index(self, key: str) -> Optional[int]:
        """
        Encuentra el índice de una clave en la tabla.

        Args:
            key: Clave a buscar.
        Returns:
            Índice si se encuentra, None si no.
        """
        index = self._hash_function(key)
        original_index = index

        while True:
            entry = self._table[index]

            if entry is None:
                return None

            if not entry.is_deleted and entry.key == key:
                return index

            index = (index + 1) % self._capacity
            if index == original_index:
                return None

    # ── Eliminación O(1) amortizado ──

    def delete(self, key: str) -> bool:
        """
        Elimina un usuario de la tabla hash (borrado lógico).

        Complejidad: O(1) amortizado.

        Args:
            key: Email del usuario a eliminar.
        Returns:
            True si se eliminó, False si no se encontró.
        """
        index = self._find_index(key)
        if index is not None:
            self._table[index].is_deleted = True
            self._size -= 1
            return True
        return False

    # ── Resize O(n) ──

    def _resize(self) -> None:
        """
        Duplica la capacidad de la tabla y re-hashea todos los elementos.

        Complejidad: O(n) donde n es la cantidad de elementos.
        Se ejecuta cuando load_factor > 0.75.
        """
        old_table = self._table
        self._capacity *= 2
        self._table = [None] * self._capacity
        self._size = 0
        self._collisions = 0

        for entry in old_table:
            if entry is not None and not entry.is_deleted:
                self.insert(entry.key, entry.value)

    # ── Utilidades ──

    def get_all(self) -> list:
        """Retorna todos los usuarios activos. O(n)"""
        result = []
        for entry in self._table:
            if entry is not None and not entry.is_deleted:
                result.append(entry.value)
        return result

    def contains(self, key: str) -> bool:
        """Verifica si una clave existe. O(1) amortizado."""
        return self._find_index(key) is not None

    def get_load_factor(self) -> float:
        """Retorna el factor de carga actual."""
        return self._size / self._capacity

    def get_info(self) -> dict:
        """Info de la tabla hash para panel admin."""
        return {
            "capacidad": self._capacity,
            "elementos": self._size,
            "load_factor": round(self.get_load_factor(), 4),
            "colisiones_totales": self._collisions,
            "threshold": self.LOAD_FACTOR_THRESHOLD,
        }

    def get_size(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0

    def clear(self) -> None:
        """Vacía la tabla hash. O(n)"""
        self._table = [None] * self.INITIAL_CAPACITY
        self._capacity = self.INITIAL_CAPACITY
        self._size = 0
        self._collisions = 0
