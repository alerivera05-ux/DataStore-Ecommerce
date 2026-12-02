"""
Router de Autenticación — Endpoints de usuarios (Tabla Hash)
"""

from fastapi import APIRouter, HTTPException, Depends, Header
from models import UserCreate, UserLogin, TokenResponse, MessageResponse, UserUpdate
from services.auth_service import AuthService

router = APIRouter(prefix="/api/auth", tags=["Autenticación - Tabla Hash"])

auth = AuthService()

def get_current_user(authorization: str = Header(None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Token no proporcionado")
    
    token = authorization.split(" ")[1]
    payload = auth.verify_token(token)
    if payload is None:
        raise HTTPException(status_code=401, detail="Token inválido o expirado")
    
    return payload


@router.post("/register", summary="Registrar usuario",
             description="Registra un nuevo usuario. Inserta en la Tabla Hash O(1) y encripta la contraseña con bcrypt.")
def register(user: UserCreate):
    result = auth.register(user.nombre, user.email, user.password)
    if result is None:
        raise HTTPException(status_code=400, detail="El email ya está registrado")
    return {"message": "Usuario registrado exitosamente", "user": result}


@router.post("/login", summary="Iniciar sesión",
             description="Autentica un usuario. Búsqueda en Tabla Hash O(1). Retorna token JWT.")
def login(credentials: UserLogin):
    result = auth.login(credentials.email, credentials.password)
    if result is None:
        raise HTTPException(status_code=401, detail="Credenciales inválidas")
    return result


@router.get("/verify/{token}", summary="Verificar token",
            description="Verifica y decodifica un token JWT.")
def verify_token(token: str):
    payload = auth.verify_token(token)
    if payload is None:
        raise HTTPException(status_code=401, detail="Token inválido o expirado")
    return {"valid": True, "user": payload}


@router.get("/users", summary="Listar usuarios",
            description="Retorna todos los usuarios registrados (sin contraseñas). Solo admin.")
def get_users(current_user: dict = Depends(get_current_user)):
    if current_user["rol"] != "admin":
        raise HTTPException(status_code=403, detail="Acceso denegado. Solo administradores.")
    return {"users": auth.get_all_users(), "total": auth.hash_table.get_size()}


@router.get("/hash-info", summary="Info de la Tabla Hash",
            description="Retorna capacidad, load factor, colisiones totales de la Tabla Hash.")
def get_hash_info(current_user: dict = Depends(get_current_user)):
    if current_user["rol"] != "admin":
        raise HTTPException(status_code=403, detail="Acceso denegado. Solo administradores.")
    return auth.get_hash_info()


@router.get("/me", summary="Obtener perfil actual")
def get_me(current_user: dict = Depends(get_current_user)):
    user = auth.get_user_by_email(current_user["sub"])
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return user


@router.put("/me", summary="Actualizar perfil actual")
def update_me(data: UserUpdate, current_user: dict = Depends(get_current_user)):
    # Convertir a dict eliminando Nones
    update_data = data.model_dump(exclude_unset=True)
    
    result = auth.update_profile(
        user_id=current_user["id"],
        old_email=current_user["sub"],
        data=update_data
    )
    
    if result is None:
        raise HTTPException(status_code=400, detail="No se pudo actualizar el perfil (tal vez el email ya existe)")
    
    return {"message": "Perfil actualizado exitosamente", "user": result}
