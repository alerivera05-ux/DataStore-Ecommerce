-- ============================================================
-- E-Commerce con Estructuras de Datos
-- Script de inicialización de la base de datos
-- ============================================================

USE ecommerce_ed2;

-- ─── Tabla de Productos (persistencia del Árbol AVL) ───
CREATE TABLE IF NOT EXISTS productos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(255) NOT NULL,
    descripcion TEXT,
    precio DECIMAL(10,2) NOT NULL,
    stock INT DEFAULT 0,
    categoria VARCHAR(100) DEFAULT 'General',
    imagen_url VARCHAR(500) DEFAULT '',
    activo BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_nombre (nombre),
    INDEX idx_categoria (categoria),
    INDEX idx_precio (precio)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ─── Tabla de Usuarios (persistencia de la Tabla Hash) ───
CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    rol ENUM('cliente', 'admin') DEFAULT 'cliente',
    activo BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_email (email)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ─── Tabla de Pedidos (persistencia de la Cola FIFO) ───
CREATE TABLE IF NOT EXISTS pedidos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT NOT NULL,
    estado ENUM('pendiente', 'procesando', 'completado', 'cancelado') DEFAULT 'pendiente',
    total DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    direccion_envio TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    processed_at TIMESTAMP NULL,
    completed_at TIMESTAMP NULL,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE,
    INDEX idx_estado (estado),
    INDEX idx_usuario (usuario_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ─── Tabla de Items del Pedido ───
CREATE TABLE IF NOT EXISTS pedido_items (
    id INT AUTO_INCREMENT PRIMARY KEY,
    pedido_id INT NOT NULL,
    producto_id INT NOT NULL,
    cantidad INT NOT NULL DEFAULT 1,
    precio_unitario DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (pedido_id) REFERENCES pedidos(id) ON DELETE CASCADE,
    FOREIGN KEY (producto_id) REFERENCES productos(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ─── Datos Semilla: Usuario Admin ───
INSERT INTO usuarios (nombre, email, password_hash, rol) VALUES
('Administrador', 'admin@ecommerce.bo', '$2b$12$sQx8g563KisVrD55Y97wouhh09xFcGd32AOWerTONDDzXwwy3lIvC', 'admin');
-- Contraseña del admin: admin123 (hash bcrypt)

-- ─── Datos Semilla: Productos de ejemplo ───
INSERT INTO productos (nombre, descripcion, precio, stock, categoria, imagen_url) VALUES
('Audifonos Bluetooth Sony', 'Audifonos inalámbricos con cancelación de ruido activa', 350.00, 25, 'Electrónica', ''),
('Camiseta Deportiva Nike', 'Camiseta de algodón transpirable para deporte', 120.00, 50, 'Ropa', ''),
('Laptop Lenovo ThinkPad', 'Laptop empresarial con Intel i7 y 16GB RAM', 6500.00, 10, 'Electrónica', ''),
('Mochila North Face', 'Mochila resistente al agua con compartimento para laptop', 280.00, 30, 'Accesorios', ''),
('Zapatillas Adidas Ultraboost', 'Zapatillas para running con tecnología Boost', 890.00, 20, 'Calzado', ''),
('Smartwatch Samsung Galaxy', 'Reloj inteligente con monitor de salud y GPS', 1200.00, 15, 'Electrónica', ''),
('Libro Clean Code', 'Guía de buenas prácticas de programación por Robert C. Martin', 85.00, 40, 'Libros', ''),
('Teclado Mecánico Logitech', 'Teclado mecánico RGB con switches Cherry MX', 450.00, 18, 'Electrónica', ''),
('Pantalon Jeans Levis', 'Jeans clásicos de corte recto en azul oscuro', 250.00, 35, 'Ropa', ''),
('Mouse Inalámbrico Razer', 'Mouse gaming de alta precisión con sensor óptico', 320.00, 22, 'Electrónica', ''),
('Botella Térmica Stanley', 'Botella de acero inoxidable que mantiene temperatura 24hrs', 150.00, 45, 'Accesorios', ''),
('Cargador Portátil Anker', 'Power bank de 20000mAh con carga rápida', 180.00, 28, 'Electrónica', '');
