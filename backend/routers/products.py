"""
Router de Productos — Endpoints del catálogo (Árbol AVL)
"""

from fastapi import APIRouter, HTTPException, Depends
from models import ProductCreate, ProductUpdate, ProductResponse, MessageResponse
from services.catalog_service import CatalogService

router = APIRouter(prefix="/api/products", tags=["Productos - Árbol AVL"])

# Instancia global del servicio
catalog = CatalogService()


@router.get("/", summary="Listar catálogo ordenado",
            description="Retorna todos los productos ordenados alfabéticamente A→Z usando recorrido In-Order del Árbol AVL. Complejidad: O(n)")
def get_products():
    """Recorrido In-Order del Árbol AVL → catálogo ordenado."""
    return {"products": catalog.get_all_sorted(), "total": catalog.tree.get_size()}


@router.get("/pre-order", summary="Recorrido Pre-Order",
            description="Retorna productos en recorrido Pre-Order del Árbol AVL. Complejidad: O(n)")
def get_products_pre_order():
    return {"products": catalog.get_pre_order(), "traversal": "pre-order"}


@router.get("/post-order", summary="Recorrido Post-Order",
            description="Retorna productos en recorrido Post-Order del Árbol AVL. Complejidad: O(n)")
def get_products_post_order():
    return {"products": catalog.get_post_order(), "traversal": "post-order"}


@router.get("/tree-info", summary="Información del Árbol AVL",
            description="Retorna altura, total de nodos, balance de la raíz y más info del Árbol AVL.")
def get_tree_info():
    return catalog.get_tree_info()


@router.get("/tree-structure", summary="Estructura del Árbol AVL",
            description="Retorna la estructura completa del árbol en JSON para visualización gráfica.")
def get_tree_structure():
    return {"tree": catalog.get_tree_structure()}


@router.get("/search", summary="Buscar productos",
            description="Búsqueda parcial por nombre en el Árbol AVL. Complejidad: O(n)")
def search_products(q: str = ""):
    if not q:
        return {"products": [], "query": q}
    results = catalog.search_partial(q)
    return {"products": results, "query": q, "total": len(results)}


@router.get("/range/{min_name}/{max_name}", summary="Búsqueda por rango",
            description="Busca productos en un rango alfabético. Complejidad: O(log n + k)")
def search_range(min_name: str, max_name: str):
    results = catalog.search_by_range(min_name, max_name)
    return {"products": results, "range": [min_name, max_name], "total": len(results)}


@router.get("/{product_id}", summary="Obtener producto por ID",
            description="Busca un producto específico por su ID.")
def get_product(product_id: int):
    product = catalog.get_product_by_id(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return product


@router.post("/", summary="Agregar producto",
             description="Inserta un nuevo producto en el Árbol AVL y MySQL. Complejidad: O(log n)")
def create_product(product: ProductCreate):
    result = catalog.add_product(product.model_dump())
    return {"message": "Producto creado exitosamente", "product": result}


@router.put("/{product_id}", summary="Actualizar producto",
            description="Actualiza un producto existente. Reconstruye el árbol si cambia el nombre.")
def update_product(product_id: int, product: ProductUpdate):
    data = {k: v for k, v in product.model_dump().items() if v is not None}
    result = catalog.update_product(product_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return {"message": "Producto actualizado", "product": result}


@router.delete("/{product_id}", summary="Eliminar producto",
               description="Elimina un producto del Árbol AVL. Complejidad: O(log n)")
def delete_product(product_id: int):
    success = catalog.delete_product(product_id)
    if not success:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return {"message": "Producto eliminado exitosamente", "success": True}


@router.post("/reload", summary="Recargar árbol",
             description="Recarga el Árbol AVL desde la base de datos.")
def reload_tree():
    catalog.reload()
    return {"message": "Árbol recargado", "total": catalog.tree.get_size()}
