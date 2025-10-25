-- 1. Crear la base de datos
CREATE DATABASE bdcalzado;

-- 2. Usar la base de datos
USE bdcalzado;

-- 3. Crear la tabla productos
CREATE TABLE IF NOT EXISTS productos_cal (
    Id INT AUTO_INCREMENT PRIMARY KEY,
    Nombre VARCHAR(100) NOT NULL,
    Descripcion TEXT,
    Precio DECIMAL(10, 2),
    exisinvent INT
);

-- 4. Insertar datos de ejemplo
INSERT INTO productos_cal (Nombre, Descripcion, Precio, exisinvent) VALUES
('nike for one', 'blanca negra', 450000.00, 25),
('adidas lexus', 'blanca roja', 350000.00, 15),
('nike tempus', 'negra running', 390000.00, 10),
('convesr', 'tela negro', 150000.00, 8),
('colegial', 'negro hombre', 80000.00, 40),
('colegial blnco', 'blanco niña', 180000.00, 5),
('adidas forum', 'blanca negra unisex', 95000.00, 12),
('adidas campus', 'roja blanca unisex', 110000.00, 18),
('nike clasica', 'negra blanca hombre', 38000.00, 30),
('nike sb', 'verde blanca unisex', 27000.00, 20);
