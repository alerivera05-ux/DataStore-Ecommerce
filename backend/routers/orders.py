"""
Router de Pedidos — Endpoints de la Cola FIFO
"""

from fastapi import APIRouter, HTTPException
from models import OrderCreate
from services.order_service import OrderService
from services.auth_service import AuthService

router = APIRouter(prefix="/api/orders", tags=["Pedidos - Cola FIFO"])

order_service = OrderService()
auth = AuthService()


@router.post("/", summary="Crear pedido",
             description="Crea un pedido y lo agrega a la cola FIFO. enqueue() → O(1)")
def create_order(order: OrderCreate, user_email: str = ""):
    """Crea un pedido. Requiere email del usuario autenticado."""
    # Buscar usuario
    user = auth.get_user_by_email(user_email) if user_email else None
    if not user and user_email:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    usuario_id = user["id"] if user else 1  # Default al admin para pruebas

    items = [{"producto_id": i.producto_id, "cantidad": i.cantidad} for i in order.items]
    result = order_service.create_order(usuario_id, items, order.direccion_envio or "")

    if result is None:
        raise HTTPException(status_code=400, detail="Error al crear pedido. Verifique stock y productos.")
    return {"message": "Pedido creado y agregado a la cola", "order": result}


@router.get("/pending", summary="Ver pedidos pendientes",
            description="Retorna la cola completa de pedidos pendientes en orden FIFO. O(n)")
def get_pending():
    pending = order_service.get_pending()
    return {"orders": pending, "total": len(pending)}


@router.post("/process", summary="Procesar siguiente pedido",
             description="Procesa el siguiente pedido de la cola (FIFO). dequeue() → O(1)")
def process_next():
    order = order_service.process_next()
    if order is None:
        raise HTTPException(status_code=404, detail="No hay pedidos pendientes en la cola")
    return {"message": "Pedido procesado", "order": order}


@router.get("/next", summary="Ver siguiente pedido",
            description="Ve el siguiente pedido sin procesarlo. peek() → O(1)")
def peek_next():
    order = order_service.peek_next()
    if order is None:
        return {"message": "La cola está vacía", "order": None}
    return {"order": order}


@router.get("/all", summary="Historial de pedidos",
            description="Retorna todos los pedidos (incluye procesados y completados).")
def get_all_orders():
    return {"orders": order_service.get_all_orders()}


@router.get("/queue-info", summary="Info de la Cola",
            description="Retorna total pendientes, si está vacía y el siguiente pedido.")
def get_queue_info():
    return order_service.get_queue_info()


@router.post("/reload", summary="Recargar cola",
             description="Recarga la cola de pedidos pendientes desde la base de datos.")
def reload_queue():
    order_service._load_from_db()
    return {"message": "Cola recargada", "total": order_service.queue.size()}
