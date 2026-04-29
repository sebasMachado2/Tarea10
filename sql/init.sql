CREATE TABLE IF NOT EXISTS usuarios (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    rol VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO usuarios (nombre, email, rol)
VALUES 
('Administrador', 'admin@redes.local', 'admin'),
('Usuario Prueba', 'usuario@redes.local', 'cliente')
ON CONFLICT (email) DO NOTHING;