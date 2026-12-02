# 🛒 DataStore — E-Commerce con Estructuras de Datos

Sistema E-Commerce que implementa **Árboles AVL**, **Tablas Hash** y **Colas FIFO** para optimizar búsqueda, autenticación y procesamiento de pedidos.

## 🏗️ Estructuras de Datos Implementadas

| Estructura | Uso | Complejidad |
|-----------|-----|-------------|
| 🌳 **Árbol AVL** | Catálogo de productos (ordenado por nombre) | Búsqueda/Inserción/Eliminación: **O(log n)** |
| #️⃣ **Tabla Hash** | Autenticación de usuarios (direccionamiento abierto) | Inserción/Búsqueda: **O(1)** amortizado |
| 📋 **Cola FIFO** | Procesamiento de pedidos (nodos enlazados) | Enqueue/Dequeue: **O(1)** |

## 🐳 Requisitos

- **Docker** y **Docker Compose** instalados
- Puerto **8080** (web), **8000** (API), **3306** (MySQL), **8081** (phpMyAdmin) disponibles

## 🚀 Inicio Rápido

```bash
# 1. Clonar el repositorio
git clone <url-del-repo>
cd Estructura_Datos_2

# 2. Copiar variables de entorno
cp .env.example .env

# 3. Levantar con Docker
docker-compose up --build

# 4. Acceder
# Frontend:   http://localhost:8080
# API Docs:   http://localhost:8080/docs  (Swagger UI)
# phpMyAdmin: http://localhost:8081
```

## 📁 Estructura del Proyecto

```
├── docker-compose.yml          # Orquestación de servicios
├── docker/                     # Configuraciones Docker
├── backend/                    # API Python + FastAPI
│   ├── main.py                 # Entry point
│   ├── data_structures/        # Estructuras de datos puras
│   │   ├── avl_tree.py         # Árbol AVL
│   │   ├── hash_table.py       # Tabla Hash
│   │   └── dynamic_queue.py    # Cola FIFO
│   ├── services/               # Lógica de negocio
│   ├── routers/                # Endpoints API
│   └── tests/                  # Tests unitarios
├── frontend/                   # HTML/CSS/JS
│   ├── index.html              # Catálogo
│   ├── login.html              # Login/Registro
│   ├── cart.html               # Carrito
│   └── admin.html              # Panel administración
└── docs/                       # Documentación
```

## 🧪 Tests

```bash
docker-compose exec api pytest tests/ -v
```

## 👤 Credenciales por defecto

- **Admin**: `admin@ecommerce.bo` / `admin123`

## 📖 API Documentation

Swagger UI disponible en: `http://localhost:8080/docs`

## 🛠️ Stack Tecnológico

- **Backend**: Python 3.11 + FastAPI
- **Frontend**: HTML5 + CSS3 + JavaScript (Vanilla)
- **Base de Datos**: MySQL 8.0
- **Infraestructura**: Docker + Docker Compose
- **Documentación API**: Swagger UI (integrado en FastAPI)

## 👥 Equipo

Proyecto desarrollado para la materia de Estructuras de Datos II.