"""
Servicio de Pedidos — Usa la Cola Dinámica (FIFO)
=================================================
Los pedidos pendientes se administran con una cola.
Principio FIFO: primer pedido creado = primer pedido procesado.
"""

from data_structures import DynamicQueue
from config.database import execute_query, execute_insert, execute_update


class OrderService:
    """Gestión de pedidos usando Cola Dinámica FIFO."""

    def __init__(self):
        self.queue = DynamicQueue()
        self._load_from_db()

    def _load_from_db(self) -> None:
        """Carga pedidos pendientes de MySQL a la cola (orden FIFO por fecha)."""
        self.queue.clear()
        rows = execute_query(
            """SELECT p.*, u.nombre as usuario_nombre, u.email as usuario_email
               FROM pedidos p
               JOIN usuarios u ON p.usuario_id = u.id
               WHERE p.estado = 'pendiente'
               ORDER BY p.created_at ASC, p.id ASC"""
        )
        for row in rows:
            # Cargar items del pedido
            items = execute_query(
                """SELECT pi.*, pr.nombre as producto_nombre
                   FROM pedido_items pi
                   JOIN productos pr ON pi.producto_id = pr.id
                   WHERE pi.pedido_id = %s""",
                (row["id"],)
            )
            order = {
                "id": row["id"],
                "usuario_id": row["usuario_id"],
                "usuario_nombre": row["usuario_nombre"],
                "usuario_email": row["usuario_email"],
                "estado": row["estado"],
                "total": float(row["total"]),
                "direccion_envio": row.get("direccion_envio", ""),
                "created_at": str(row["created_at"]) if row.get("created_at") else None,
                "items": [
                    {
                        "producto_id": i["producto_id"],
                        "producto_nombre": i["producto_nombre"],
                        "cantidad": i["cantidad"],
                        "precio_unitario": float(i["precio_unitario"]),
                    }
                    for i in items
                ],
            }
            self.queue.enqueue(order)

    def create_order(self, usuario_id: int, items: list, direccion: str = "") -> dict | None:
        """
        Crea un nuevo pedido y lo agrega a la cola.

        enqueue() → O(1)

        Args:
            usuario_id: ID del usuario.
            items: Lista de {producto_id, cantidad}.
            direccion: Dirección de envío.
        Returns:
            Datos del pedido creado.
        """
        # Calcular total
        total = 0.0
        order_items = []

        for item in items:
            rows = execute_query(
                "SELECT id, nombre, precio, stock FROM productos WHERE id = %s AND activo = TRUE",
                (item["producto_id"],)
            )
            if not rows:
                return None
            product = rows[0]

            if product["stock"] < item["cantidad"]:
                return None

            precio = float(product["precio"])
            subtotal = precio * item["cantidad"]
            total += subtotal
            order_items.append({
                "producto_id": product["id"],
                "producto_nombre": product["nombre"],
                "cantidad": item["cantidad"],
                "precio_unitario": precio,
            })

            # Reducir stock
            execute_update(
                "UPDATE productos SET stock = stock - %s WHERE id = %s",
                (item["cantidad"], product["id"])
            )

        # Insertar pedido en BD
        order_id = execute_insert(
            "INSERT INTO pedidos (usuario_id, total, direccion_envio) VALUES (%s, %s, %s)",
            (usuario_id, total, direccion)
        )

        # Insertar items
        for oi in order_items:
            execute_insert(
                "INSERT INTO pedido_items (pedido_id, producto_id, cantidad, precio_unitario) VALUES (%s, %s, %s, %s)",
                (order_id, oi["producto_id"], oi["cantidad"], oi["precio_unitario"])
            )

        order = {
            "id": order_id,
            "usuario_id": usuario_id,
            "estado": "pendiente",
            "total": total,
            "direccion_envio": direccion,
            "items": order_items,
        }

        # Agregar a la cola O(1)
        self.queue.enqueue(order)

        return order

    def process_next(self) -> dict | None:
        """
        Procesa el siguiente pedido en la cola (FIFO).

        dequeue() → O(1)

        Returns:
            Datos del pedido procesado, None si la cola está vacía.
        """
        order = self.queue.dequeue()
        if order is None:
            return None

        # Actualizar estado en BD
        execute_update(
            "UPDATE pedidos SET estado = 'procesando', processed_at = NOW() WHERE id = %s",
            (order["id"],)
        )
        order["estado"] = "procesando"
        return order

    def peek_next(self) -> dict | None:
        """Ve el siguiente pedido sin procesarlo. peek() → O(1)"""
        return self.queue.peek()

    def get_pending(self) -> list:
        """Retorna todos los pedidos pendientes. O(n)"""
        return self.queue.to_list()

    def get_all_orders(self) -> list:
        """Retorna todos los pedidos desde BD (incluye procesados)."""
        rows = execute_query(
            """SELECT p.*, u.nombre as usuario_nombre
               FROM pedidos p JOIN usuarios u ON p.usuario_id = u.id
               ORDER BY p.created_at DESC"""
        )
        result = []
        for row in rows:
            result.append({
                "id": row["id"],
                "usuario_id": row["usuario_id"],
                "usuario_nombre": row["usuario_nombre"],
                "estado": row["estado"],
                "total": float(row["total"]),
                "created_at": str(row["created_at"]) if row.get("created_at") else None,
            })
        return result

    def get_queue_info(self) -> dict:
        """Info de la cola para panel admin."""
        return self.queue.get_info()
