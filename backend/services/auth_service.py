"""
Servicio de Autenticación — Usa la Tabla Hash
==============================================
Gestión de usuarios con Tabla Hash en memoria.
Contraseñas encriptadas con bcrypt.
Tokens JWT para sesiones.
"""

import os
import bcrypt
from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError

from data_structures import HashTable
from config.database import execute_query, execute_insert


SECRET_KEY = os.getenv("SECRET_KEY", "supersecretkey123")
ALGORITHM = "HS256"
TOKEN_EXPIRE_HOURS = 24


class AuthService:
    """Gestión de autenticación usando Tabla Hash."""

    def __init__(self):
        self.hash_table = HashTable()
        self._load_from_db()

    def _load_from_db(self) -> None:
        """Carga usuarios de MySQL a la tabla hash."""
        self.hash_table.clear()
        rows = execute_query("SELECT * FROM usuarios WHERE activo = TRUE")
        for row in rows:
            user = {
                "id": row["id"],
                "nombre": row["nombre"],
                "email": row["email"],
                "password_hash": row["password_hash"],
                "rol": row["rol"],
                "created_at": str(row["created_at"]) if row.get("created_at") else None,
            }
            self.hash_table.insert(row["email"], user)

    def register(self, nombre: str, email: str, password: str) -> dict | None:
        """
        Registra un nuevo usuario.

        Args:
            nombre: Nombre completo.
            email: Email único.
            password: Contraseña en texto plano (se encripta).
        Returns:
            Datos del usuario creado, None si el email ya existe.
        """
        # Verificar si ya existe en la tabla hash O(1)
        if self.hash_table.contains(email):
            return None

        # Encriptar contraseña con bcrypt
        password_hash = bcrypt.hashpw(
            password.encode("utf-8"), bcrypt.gensalt()
        ).decode("utf-8")

        # Guardar en MySQL
        user_id = execute_insert(
            "INSERT INTO usuarios (nombre, email, password_hash, rol) VALUES (%s, %s, %s, %s)",
            (nombre, email, password_hash, "cliente")
        )

        user = {
            "id": user_id,
            "nombre": nombre,
            "email": email,
            "password_hash": password_hash,
            "rol": "cliente",
        }

        # Insertar en tabla hash O(1)
        self.hash_table.insert(email, user)

        return {k: v for k, v in user.items() if k != "password_hash"}

    def login(self, email: str, password: str) -> dict | None:
        """
        Autentica un usuario y genera token JWT.

        Búsqueda en tabla hash O(1).

        Args:
            email: Email del usuario.
            password: Contraseña en texto plano.
        Returns:
            Dict con token y datos del usuario, None si credenciales inválidas.
        """
        # Buscar en tabla hash O(1)
        user = self.hash_table.search(email)
        if user is None:
            return None

        # Verificar contraseña con bcrypt
        if not bcrypt.checkpw(
            password.encode("utf-8"),
            user["password_hash"].encode("utf-8")
        ):
            return None

        # Generar token JWT
        token = self._create_token(user)

        return {
            "access_token": token,
            "token_type": "bearer",
            "user": {k: v for k, v in user.items() if k != "password_hash"},
        }

    def _create_token(self, user: dict) -> str:
        """Genera un JWT con datos del usuario."""
        payload = {
            "sub": user["email"],
            "id": user["id"],
            "rol": user["rol"],
            "nombre": user["nombre"],
            "exp": datetime.now(timezone.utc) + timedelta(hours=TOKEN_EXPIRE_HOURS),
        }
        return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

    def verify_token(self, token: str) -> dict | None:
        """
        Verifica y decodifica un token JWT.

        Returns:
            Payload del token si es válido, None si no.
        """
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            return payload
        except JWTError:
            return None

    def get_user_by_email(self, email: str) -> dict | None:
        """Busca usuario por email. O(1) en tabla hash."""
        user = self.hash_table.search(email)
        if user:
            return {k: v for k, v in user.items() if k != "password_hash"}
        return None

    def get_all_users(self) -> list:
        """Retorna todos los usuarios (sin passwords)."""
        users = self.hash_table.get_all()
        return [{k: v for k, v in u.items() if k != "password_hash"} for u in users]

    def get_hash_info(self) -> dict:
        """Info de la tabla hash para panel admin."""
        return self.hash_table.get_info()

    def update_profile(self, user_id: int, old_email: str, data: dict) -> dict | None:
        """
        Actualiza el perfil de un usuario.
        
        Args:
            user_id: ID del usuario.
            old_email: Email actual (usado como key en hash table).
            data: Diccionario con campos a actualizar (nombre, email, password).
        Returns:
            Datos actualizados del usuario, o None si el nuevo email ya existe.
        """
        user = self.hash_table.search(old_email)
        if not user or user["id"] != user_id:
            return None

        # Si cambia el email, verificar que no esté tomado
        new_email = data.get("email")
        if new_email and new_email != old_email:
            if self.hash_table.contains(new_email):
                return None
            # Eliminar la entrada vieja de la tabla hash
            self.hash_table.remove(old_email)
            user["email"] = new_email
        else:
            new_email = old_email

        # Actualizar campos
        if "nombre" in data and data["nombre"]:
            user["nombre"] = data["nombre"]
        
        if "password" in data and data["password"]:
            user["password_hash"] = bcrypt.hashpw(
                data["password"].encode("utf-8"), bcrypt.gensalt()
            ).decode("utf-8")

        # Guardar en MySQL
        execute_insert(
            "UPDATE usuarios SET nombre = %s, email = %s, password_hash = %s WHERE id = %s",
            (user["nombre"], user["email"], user["password_hash"], user_id)
        )

        # Re-insertar en tabla hash (importante si el email cambió)
        self.hash_table.insert(user["email"], user)

        return {k: v for k, v in user.items() if k != "password_hash"}
