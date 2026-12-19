CREATE TABLE IF NOT EXISTS products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    description TEXT,
    price NUMERIC(10, 2) NOT NULL CHECK (price >= 0),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS orders (
    id SERIAL PRIMARY KEY,
    customer_name VARCHAR(150) NOT NULL,
    total_amount NUMERIC(10, 2) NOT NULL CHECK (total_amount >= 0),
    status VARCHAR(50) DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO products (name, description, price)
VALUES
    ('Wireless Headphones', 'Premium wireless headphones with clear sound.', 1999.00),
    ('Smart Watch', 'Smart watch with fitness tracking features.', 2499.00),
    ('Mechanical Keyboard', 'Mechanical keyboard for work and gaming.', 3499.00),
    ('Gaming Mouse', 'High precision gaming mouse.', 1299.00)
ON CONFLICT DO NOTHING;
