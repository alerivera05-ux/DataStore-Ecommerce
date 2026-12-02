"""
Modelos Pydantic — Esquemas de datos para la API
"""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


# ─── Producto ───

class ProductBase(BaseModel):
    nombre: str = Field(..., min_length=1, max_length=255, description="Nombre del producto")
    descripcion: Optional[str] = Field("", description="Descripción del producto")
    precio: float = Field(..., gt=0, description="Precio en Bs")
    stock: int = Field(0, ge=0, description="Cantidad en stock")
    categoria: str = Field("General", description="Categoría del producto")
    imagen_url: Optional[str] = Field("", description="URL de la imagen")


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    nombre: Optional[str] = None
    descripcion: Optional[str] = None
    precio: Optional[float] = None
    stock: Optional[int] = None
    categoria: Optional[str] = None
    imagen_url: Optional[str] = None


class ProductResponse(ProductBase):
    id: int
    activo: bool = True
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# ─── Usuario ───

class UserBase(BaseModel):
    nombre: str = Field(..., min_length=1, max_length=255)
    email: str = Field(..., min_length=5, max_length=255)


class UserCreate(UserBase):
    password: str = Field(..., min_length=6)


class UserUpdate(BaseModel):
    nombre: Optional[str] = Field(None, min_length=1, max_length=255)
    email: Optional[str] = Field(None, min_length=5, max_length=255)
    password: Optional[str] = Field(None, min_length=6)


class UserLogin(BaseModel):
    email: str
    password: str


class UserResponse(UserBase):
    id: int
    rol: str = "cliente"
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# ─── Pedido ───

class OrderItem(BaseModel):
    producto_id: int
    cantidad: int = Field(1, ge=1)


class OrderCreate(BaseModel):
    items: list[OrderItem] = Field(..., min_length=1)
    direccion_envio: Optional[str] = ""


class OrderResponse(BaseModel):
    id: int
    usuario_id: int
    estado: str
    total: float
    direccion_envio: Optional[str]
    created_at: Optional[datetime] = None
    items: Optional[list] = None

    class Config:
        from_attributes = True


# ─── Respuestas genéricas ───

class MessageResponse(BaseModel):
    message: str
    success: bool = True


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse
