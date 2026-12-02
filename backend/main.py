"""
E-Commerce con Estructuras de Datos — Entry Point
==================================================
FastAPI application con Swagger UI integrado.

Estructuras implementadas:
- Árbol AVL → Catálogo de productos
- Tabla Hash → Autenticación de usuarios
- Cola FIFO → Procesamiento de pedidos
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.responses import HTMLResponse
from routers import products, auth, orders

app = FastAPI(
    title="E-Commerce - Estructuras de Datos",
    description="""
## Sistema E-Commerce con Estructuras de Datos Avanzadas

Este sistema implementa tres estructuras de datos no lineales para optimizar
las operaciones fundamentales de un e-commerce:

### Arbol AVL (Catalogo de Productos)
- Busqueda, insercion y eliminacion en **O(log n)**
- Auto-balanceo con rotaciones LL, RR, RL
- Recorridos: In-Order, Pre-Order, Post-Order
- Busqueda por rango alfabetico

### Tabla Hash (Autenticacion de Usuarios)
- Insercion y busqueda en **O(1)** amortizado
- Direccionamiento abierto (Linear Probing)
- Contrasenas encriptadas con bcrypt
- Resize automatico cuando load_factor > 0.75

### Cola Dinamica FIFO (Pedidos)
- Enqueue y dequeue en **O(1)**
- Nodos enlazados (memoria dinamica)
- Principio FIFO: primer pedido = primer procesado
    """,
    version="1.0.0",
    docs_url=None,  # Desactivamos el swagger por defecto
    redoc_url="/redoc",
)

@app.get("/docs", include_in_schema=False)
async def custom_swagger_ui_html():
    html = get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title=app.title + " - Swagger UI",
        oauth2_redirect_url=app.swagger_ui_oauth2_redirect_url,
        swagger_js_url="https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui-bundle.js",
        swagger_css_url="https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui.css",
    )
    
    # Inyectamos el tema oscuro directamente en el cuerpo del HTML
    dark_html = html.body.decode("utf-8").replace(
        "</head>",
        """
        <link rel="stylesheet" type="text/css" href="https://cdn.jsdelivr.net/npm/swagger-ui-themes@3.0.0/themes/3.x/theme-material.css">
        <style>
            /* Fondo General */
            .swagger-ui { background-color: #1b1b1b !important; color: #e0e0e0 !important; }
            .swagger-ui .topbar { background-color: #000 !important; }
            .swagger-ui .scheme-container { background-color: #222 !important; color: #fff !important; }
            
            /* Titulos Principales y Descripcion */
            .swagger-ui .info .title { color: #fff !important; }
            .swagger-ui .info h2, .swagger-ui .info h3, .swagger-ui .info h4, .swagger-ui .info h5 { color: #fff !important; }
            .swagger-ui .info p, .swagger-ui .info li, .swagger-ui .info td { color: #e0e0e0 !important; }
            
            /* Barras de Endpoints (GET, POST, etc) */
            .swagger-ui .opblock { border-radius: 8px !important; box-shadow: 0 4px 6px rgba(0,0,0,0.3) !important; }
            .swagger-ui .opblock .opblock-summary { background-color: #252525 !important; border-color: #333 !important; }
            .swagger-ui .opblock .opblock-summary-path, 
            .swagger-ui .opblock .opblock-summary-description { color: #fff !important; }
            
            /* Secciones Internas */
            .swagger-ui .opblock-body { background-color: #1b1b1b !important; }
            .swagger-ui .opblock-section-header { background-color: #2d2d2d !important; color: #fff !important; border-bottom: 1px solid #444 !important; }
            .swagger-ui .opblock-section-title, 
            .swagger-ui .opblock-section-title span,
            .swagger-ui .opblock-section-title h4 { color: #fff !important; font-weight: bold !important; }
            .swagger-ui .opblock-description-wrapper p,
            .swagger-ui .opblock-description-wrapper span { color: #fff !important; font-size: 14px !important; }
            
            /* Request Body y Parametros */
            .swagger-ui .opblock-section-header h4 span { color: #fff !important; }
            .swagger-ui .parameter__name, .swagger-ui .parameter__type { color: #fff !important; }
            
            /* Tablas y Resultados */
            .swagger-ui .responses-wrapper, .swagger-ui .parameters-container { background-color: #1b1b1b !important; }
            .swagger-ui .responses-wrapper h4 { color: #fff !important; }
            .swagger-ui table thead tr td, .swagger-ui table thead tr th { color: #fff !important; border-bottom: 1px solid #444 !important; }
            .swagger-ui .responses-table, .swagger-ui .parameters-table { background-color: #252525 !important; }
            .swagger-ui .response-col_status, .swagger-ui .response-col_description { color: #fff !important; }
            .swagger-ui .response-col_links { color: #fff !important; }
            .swagger-ui .opblock-body pre { background-color: #000 !important; color: #fff !important; }
            
            /* Pestañas (Example Value / Schema) */
            .swagger-ui .tab li button.tablinks { color: #fff !important; }
            .swagger-ui .tabli { color: #fff !important; }
            .swagger-ui .tabli * { color: #fff !important; opacity: 1 !important; }
            .swagger-ui .tabli button, .swagger-ui .tabli a { color: #fff !important; text-decoration: none !important; }
            .swagger-ui .tabli.active { border-bottom: 2px solid #fff !important; }
            .swagger-ui .tabli.active * { font-weight: bold !important; }
            .swagger-ui .model-example .tabli { border-right: 1px solid #444 !important; padding-right: 10px !important; }
            
            /* Esquemas (Models) */
            .swagger-ui section.models { border: 1px solid #333 !important; border-radius: 8px !important; background-color: #1b1b1b !important; padding: 20px !important; }
            .swagger-ui section.models h4 { color: #fff !important; background-color: transparent !important; font-size: 22px !important; border-bottom: 1px solid #444 !important; padding-bottom: 10px !important; }
            .swagger-ui .model-container { background-color: #252525 !important; border-radius: 6px !important; border: 1px solid #333 !important; margin-bottom: 10px !important; padding: 10px !important; }
            .swagger-ui .model-box { background-color: transparent !important; color: #e0e0e0 !important; }
            .swagger-ui .model-title { color: #00d4ff !important; font-weight: bold !important; background: transparent !important; }
            .swagger-ui .model-hint { color: #888 !important; }
            
            /* Limpieza total de fondos blancos en botones internos de modelos */
            .swagger-ui .model-box button, 
            .swagger-ui .model-box span, 
            .swagger-ui .model-box .model-title,
            .swagger-ui .model-box .property { background: transparent !important; background-color: transparent !important; }
            
            /* Fix especifico para Swagger JSON Schema 2020-12 (Las cajas blancas rebeldes) */
            .swagger-ui button.json-schema-2020-12-accordion,
            .swagger-ui button.json-schema-2020-12-expand-deep-button {
                background-color: transparent !important;
                background: transparent !important;
                color: #fff !important;
                border: none !important;
                box-shadow: none !important;
            }
            
            /* FORZAR BLANCO en textos internos de acordeones (detail, Items, HTTPValidationError, etc) */
            .swagger-ui .json-schema-2020-12-accordion div,
            .swagger-ui .json-schema-2020-12-accordion span,
            .swagger-ui .json-schema-2020-12-property-name {
                color: #fff !important;
                opacity: 1 !important;
            }
            
            .swagger-ui button.json-schema-2020-12-accordion:hover {
                background-color: rgba(255,255,255,0.05) !important;
            }
            .swagger-ui .json-schema-2020-12-grid { color: #fff !important; }
            .swagger-ui .model-title { color: #fff !important; font-weight: bold !important; background: transparent !important; }
            
            /* Claves y Propiedades dentro de los Esquemas */
            .swagger-ui .property, 
            .swagger-ui .key, 
            .swagger-ui .model .property,
            .swagger-ui .json-schema-2020-12-property { 
                color: #fff !important; 
                font-weight: bold !important; 
            }
            
            .swagger-ui .expand-methods, .swagger-ui .expand-operation { color: #fff !important; }
            .swagger-ui button.expand-methods, .swagger-ui button.expand-operation { background: none !important; border: none !important; color: #aaa !important; }
            .swagger-ui button.expand-methods:hover { color: #fff !important; }
            
            /* Textos e Inputs */
            .swagger-ui .opblock-tag { border-bottom: 1px solid #444 !important; color: #fff !important; font-size: 18px !important; }
            .swagger-ui input, .swagger-ui textarea, .swagger-ui select { background-color: #333 !important; color: #fff !important; border: 1px solid #555 !important; }
            .swagger-ui .btn { background-color: #444 !important; color: #fff !important; border-color: #666 !important; }
            
            /* Colores de Resaltado */
            .swagger-ui .prop-type { color: #50fa7b !important; }
            .swagger-ui .prop-format { color: #8be9fd !important; }
            .swagger-ui .parameter__name { color: #00d4ff !important; font-weight: bold !important; }
            .swagger-ui .parameter__type { color: #e0e0e0 !important; }
        </style>
        </head>
        """
    )
    return HTMLResponse(dark_html)

# ─── CORS ───
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─── Routers ───
app.include_router(products.router)
app.include_router(auth.router)
app.include_router(orders.router)


@app.get("/", tags=["General"])
def root():
    """Endpoint raíz con info del sistema."""
    return {
        "nombre": "E-Commerce con Estructuras de Datos",
        "version": "1.0.0",
        "estructuras": {
            "arbol_avl": "Catálogo de productos — O(log n)",
            "tabla_hash": "Autenticación de usuarios — O(1)",
            "cola_fifo": "Procesamiento de pedidos — O(1)",
        },
        "docs": "/docs",
    }


@app.get("/api/health", tags=["General"])
def health_check():
    """Verificación de salud del sistema."""
    return {"status": "ok", "message": "Sistema funcionando correctamente"}
