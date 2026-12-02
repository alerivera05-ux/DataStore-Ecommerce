# DataStore — E-Commerce con Estructuras de Datos

Sistema web de comercio electrónico desarrollado como proyecto de demostración de competencias de la materia **Estructura de Datos II**, en la Universidad UCATEC.

**Python · FastAPI · MySQL · Docker · JavaScript**

## Información académica

| | |
| --- | --- |
| Universidad | UCATEC |
| Materia | Estructura de Datos II |
| Docente | Claudia Vasquez |
| Fecha de presentación | 10 de abril de 2026 |

### Integrantes

- Luis Cristian Vargas García
- Marcelo Alejandro Rivera Villarroel
- Kevin Albino Fuertes Quiroga
- Joshua Arandia Kippes

## Descripción del proyecto

DataStore surge de la necesidad de optimizar la gestión de productos, usuarios y pedidos en un sistema de comercio electrónico. El recorrido secuencial de listas puede resultar ineficiente a medida que aumenta el volumen de información.

La propuesta integra árboles AVL, tablas hash y colas dinámicas para mejorar las operaciones de búsqueda, almacenamiento y procesamiento de pedidos, junto con una base de datos relacional para la persistencia de información.

## Objetivos

**Objetivo general:** desarrollar e implementar un sistema de gestión de e-commerce mediante estructuras de datos que optimicen el almacenamiento, filtrado y recuperación de información, así como el procesamiento de ventas.

### Objetivos específicos

- Implementar un árbol binario de búsqueda balanceado para organizar el catálogo de productos.
- Desarrollar una tabla hash con manejo de colisiones para gestionar usuarios y autenticación.
- Aplicar una cola dinámica para administrar pedidos pendientes bajo el principio FIFO.
- Analizar la eficiencia algorítmica de las estructuras implementadas mediante la notación Big O.

## Funcionalidades

| Cliente | Administrador |
| --- | --- |
| Registro e inicio de sesión | Gestión de productos |
| Exploración y búsqueda del catálogo | Visualización de la estructura AVL |
| Carrito de compras y creación de pedidos | Consulta de información de la tabla hash |
| Gestión del perfil | Consulta y procesamiento de pedidos pendientes |

## Estructuras de datos implementadas

| Estructura | Aplicación | Complejidad temporal |
| --- | --- | --- |
| Árbol AVL | Organización del catálogo por nombre | Búsqueda exacta, inserción y eliminación: O(log n) |
| Tabla hash | Gestión y búsqueda de usuarios | Búsqueda esperada e inserción amortizada: O(1) |
| Cola dinámica FIFO | Procesamiento de pedidos | Enqueue y dequeue: O(1) |

### Árbol AVL

Árbol binario de búsqueda autobalanceable que mantiene el equilibrio mediante rotaciones simples y dobles. Utiliza recursividad para insertar, buscar y eliminar nodos. Permite recorridos In-order, Pre-order y Post-order, además de consultas por rango.

Archivos: [avl_node.py](backend/data_structures/avl_node.py) y [avl_tree.py](backend/data_structures/avl_tree.py).

### Tabla hash

Implementa una variante de la función de dispersión djb2, direccionamiento abierto con sondeo lineal para resolver colisiones y redimensionamiento automático al superar un factor de carga del 75 %. Las contraseñas se almacenan mediante hashing con bcrypt.

Archivo: [hash_table.py](backend/data_structures/hash_table.py).

### Cola dinámica FIFO

Utiliza nodos enlazados y referencias al frente y al final de la cola para insertar y retirar pedidos en tiempo constante, respetando el orden de llegada.

Archivo: [dynamic_queue.py](backend/data_structures/dynamic_queue.py).

Las complejidades indicadas corresponden a las operaciones de las estructuras en memoria, no al tiempo total de respuesta de la API o de MySQL. Un recorrido completo del árbol requiere O(n).

## Metodología y diseño

El trabajo académico se desarrolló bajo los principios de programación modular y Scrum, con una especificación de requisitos basada en ISO/IEC 29148. El informe de demostración de competencias incluye diagramas UML de casos de uso, secuencia, clases, componentes y despliegue, siguiendo el enfoque de arquitectura 4+1 como referencia.

La evaluación planteada en el informe considera la complejidad algorítmica, los tiempos de respuesta y el uso de memoria. El análisis Big O es teórico; no se presentan aquí resultados de benchmarks que no estén documentados.

## Arquitectura del sistema

```mermaid
flowchart TD
    Cliente["Cliente / Administrador"] --> Web["Nginx · HTML, CSS, JavaScript"]
    Web --> API["API REST · FastAPI"]
    API --> Auth["AuthService"]
    API --> Catalogo["CatalogService"]
    API --> Pedidos["OrderService"]
    Auth --> Hash["Tabla hash"]
    Catalogo --> AVL["Árbol AVL"]
    Pedidos --> FIFO["Cola dinámica FIFO"]
    Auth --> DB[("MySQL 8.0")]
    Catalogo --> DB
    Pedidos --> DB
    PMA["phpMyAdmin"] --> DB
```

El frontend realiza peticiones HTTP a la API REST. Los enrutadores de FastAPI delegan la lógica de negocio a los servicios, que gestionan las estructuras de datos en memoria y la persistencia en MySQL. Docker Compose organiza los cuatro servicios del entorno local: API, Nginx, MySQL y phpMyAdmin.

## Tecnologías utilizadas

| Componente | Tecnología |
| --- | --- |
| Backend | Python 3.11, FastAPI |
| Frontend | HTML5, CSS3, JavaScript |
| Base de datos | MySQL 8.0, SQL |
| Administración de base de datos | phpMyAdmin |
| Infraestructura | Docker, Docker Compose, Nginx |
| Documentación de API | Swagger UI, OpenAPI |
| Pruebas unitarias | pytest |
| Control de versiones | Git, GitHub |
| Modelado y gestión del proyecto | StarUML, Trello |

## Instalación y ejecución local

### 1. Requisitos

- Git.
- Docker Desktop o Docker Engine con Docker Compose.
- Puertos disponibles: 8080, 8000 (o 8001), 3307 y 8082.

### 2. Clonar el repositorio

```bash
git clone https://github.com/alerivera05-ux/DataStore-Ecommerce.git
cd DataStore-Ecommerce
```

### 3. Configurar las variables de entorno

En Windows (PowerShell):

```powershell
Copy-Item .env.example .env
```

En Linux o macOS:

```bash
cp .env.example .env
```

La plantilla establece `API_PORT=8000`. Si ese puerto está ocupado, cambiarlo a `8001` en el archivo `.env`. No es necesario instalar MySQL ni Python localmente para ejecutar el proyecto mediante Docker.

### 4. Iniciar los contenedores

```bash
docker compose up --build -d
docker compose ps
```

### 5. Acceder al sistema

| Servicio | Dirección |
| --- | --- |
| Tienda web | http://localhost:8080 |
| Documentación Swagger | http://localhost:8080/docs |
| API directa | http://localhost:8000/docs (o 8001 según .env) |
| phpMyAdmin | http://localhost:8082 |
| Puerto externo de MySQL | 3307 |

Cuenta de administrador de demostración: `admin@ecommerce.bo` / `admin123`.

Las credenciales incluidas son exclusivamente para pruebas locales. No utilizar en producción ni publicar el archivo `.env`.

## Estructura del repositorio

```text
DataStore-Ecommerce/
├── backend/
│   ├── config/             # Conexión a MySQL
│   ├── data_structures/    # Árbol AVL, tabla hash y cola FIFO
│   ├── models/             # Esquemas de datos
│   ├── routers/            # Endpoints de la API
│   ├── services/           # Lógica de negocio
│   ├── tests/              # Pruebas unitarias
│   ├── main.py             # Punto de entrada de FastAPI
│   └── requirements.txt
├── frontend/
│   ├── css/
│   ├── js/
│   └── *.html
├── docker/
│   ├── mysql/              # Inicialización de la base de datos
│   ├── nginx/              # Configuración del servidor web
│   └── python/             # Dockerfile del backend
├── docker-compose.yml
├── .env.example
├── README.md
└── LICENSE
```

## Pruebas unitarias

El repositorio incluye pruebas para las tres estructuras de datos. Para ejecutarlas con los contenedores activos:

```bash
docker compose exec api pytest tests/ -v
```

## Solución de problemas y cierre

Si la API no logra conectarse a MySQL después de reiniciar Docker, comprobar el estado de los contenedores, esperar a que MySQL esté saludable y reiniciar la API:

```bash
docker compose ps
docker compose restart api
docker compose logs --tail=50 api
```

Para detener los servicios sin eliminar el volumen de la base de datos:

```bash
docker compose down
```

## Conclusiones

El proyecto integra tres estructuras de datos con aplicaciones concretas en un sistema de comercio electrónico: el árbol AVL para el catálogo, la tabla hash para la gestión de usuarios y la cola FIFO para el procesamiento de pedidos. La programación modular permite separar las estructuras de datos, la lógica de negocio y la interfaz de usuario.

Este repositorio corresponde a un trabajo académico grupal, incorporado al portafolio de [alerivera05-ux](https://github.com/alerivera05-ux). No constituye un sistema preparado para producción.

## Licencia

Consultar la licencia [Apache 2.0](LICENSE) incluida en el repositorio.
