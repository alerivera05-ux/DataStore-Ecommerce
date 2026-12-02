# DataStore — E-Commerce Platform

An academic full-stack e-commerce project that applies fundamental data structures to product catalog management, user authentication, and order processing.

**Python 3.11 · FastAPI · MySQL 8.0 · Docker Compose · Nginx · JavaScript**

## Overview

DataStore was developed as a team project for the Data Structures II course. Its objective is to demonstrate how data structures and algorithmic complexity can be applied to a practical business application, combining a web storefront, a REST API, and persistent database storage.

## Features

- Product catalog with search and alphabetical range queries.
- User registration, login, and profile management.
- Shopping cart and order creation.
- Administration interface for products, users, and order processing.
- Inspection of AVL tree traversals, hash table information, and FIFO queue status.
- Interactive API documentation with Swagger UI.

## Data structures

| Structure | Application | Time complexity |
| --- | --- | --- |
| AVL tree | Product catalog indexed by name | Search, insertion, deletion: O(log n) |
| Hash table | User lookup and authentication | Expected lookup and amortized insertion: O(1) |
| Linked FIFO queue | Order processing | Enqueue and dequeue: O(1) |

The AVL tree maintains balance through rotations, the hash table uses open addressing with linear probing, and the queue processes orders in first-in, first-out order. These complexities describe the underlying data structure operations, not the total latency of database queries or API requests.

## Architecture

```mermaid
flowchart LR
    Browser["Web browser"] --> Nginx["Nginx / HTML, CSS, JS"]
    Nginx --> API["FastAPI"]
    API --> DS["AVL tree / Hash table / FIFO queue"]
    API --> DB[("MySQL 8.0")]
    PMA["phpMyAdmin"] --> DB
```

Docker Compose orchestrates the API, Nginx, MySQL, and phpMyAdmin. MySQL data is stored in a named Docker volume. Nginx serves the frontend and forwards API requests to FastAPI on the internal Docker network.

## Technology stack

| Layer | Technologies |
| --- | --- |
| Backend | Python 3.11, FastAPI |
| Frontend | HTML5, CSS3, vanilla JavaScript |
| Database | MySQL 8.0 |
| Infrastructure | Docker, Docker Compose, Nginx |
| API documentation | Swagger UI, OpenAPI |
| Testing | pytest |

## Getting started

### Prerequisites

- Git
- Docker Desktop (Windows/macOS) or Docker Engine with Docker Compose
- Available host ports: 8080, 8001 (recommended), 3307, and 8082

### 1. Clone the repository

```bash
git clone https://github.com/alerivera05-ux/DataStore-Ecommerce.git
cd DataStore-Ecommerce
```

### 2. Configure environment variables

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Linux/macOS:

```bash
cp .env.example .env
```

Open `.env` and set `API_PORT=8001` to avoid the port 8000 conflict encountered on Windows. The existing template uses 8000; either port can be used if available. Keep the internal API port at 8000.

The supplied environment values and seeded administrator account are for local demonstration only. Do not reuse them in production or commit your personal `.env` file.

### 3. Start the application

```bash
docker compose up --build -d
docker compose ps
```

### 4. Access the services

| Service | Address |
| --- | --- |
| Web storefront | http://localhost:8080 |
| Swagger UI (via Nginx) | http://localhost:8080/docs |
| Direct API (with API_PORT=8001) | http://localhost:8001/docs |
| phpMyAdmin | http://localhost:8082 |
| MySQL host port | 3307 |

Local demo administrator: `admin@ecommerce.bo` / `admin123`.

### 5. Run unit tests

```bash
docker compose exec api pytest tests/ -v
```

The repository includes unit tests for the AVL tree, hash table, and FIFO queue.

### 6. Stop the application

```bash
docker compose down
```

This preserves the database volume.

## Repository structure

```text
DataStore-Ecommerce/
├── backend/
│   ├── config/             # Database connection
│   ├── data_structures/    # AVL tree, hash table, FIFO queue
│   ├── models/             # API schemas
│   ├── routers/            # API endpoints
│   ├── services/           # Business logic
│   ├── tests/              # Unit tests
│   ├── main.py             # FastAPI entry point
│   └── requirements.txt
├── frontend/
│   ├── css/
│   ├── js/
│   └── *.html
├── docker/
│   ├── mysql/              # Database initialization
│   ├── nginx/              # Reverse proxy configuration
│   └── python/             # Backend Dockerfile
├── docker-compose.yml
├── .env.example
└── LICENSE
```

## Troubleshooting

If the API cannot connect to MySQL after restarting Docker Desktop, wait until MySQL is healthy and restart the API:

```bash
docker compose ps
docker compose restart api
docker compose logs --tail=50 api
```

If a host port is unavailable, change the corresponding variable in `.env` and run `docker compose up -d` again.

## Project context

This repository is a portfolio copy of a collaborative academic project for Data Structures II, maintained by [alerivera05-ux](https://github.com/alerivera05-ux). The original application was developed as a team, not as an individual project.

This is an educational demonstration, not a production-ready e-commerce service.

## License

See the [Apache 2.0 license](LICENSE) included in the repository.
