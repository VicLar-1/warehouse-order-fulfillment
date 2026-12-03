CREATE DATABASE IF NOT EXISTS warehouse_system;
USE warehouse_system;

CREATE TABLE warehouses (
    warehouse_id INT AUTO_INCREMENT PRIMARY KEY,
    warehouse_name VARCHAR(100) NOT NULL,
    location VARCHAR(150)
);

CREATE TABLE products (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    sku VARCHAR(50) UNIQUE,
    category VARCHAR(100)
);

CREATE TABLE inventory (
    inventory_id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INT NOT NULL,
    warehouse_id INT NOT NULL,
    quantity INT NOT NULL DEFAULT 0,
    FOREIGN KEY (product_id) REFERENCES products(product_id),
    FOREIGN KEY (warehouse_id) REFERENCES warehouses(warehouse_id)
);

CREATE TABLE customer_orders (
    order_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_name VARCHAR(100),
    customer_email VARCHAR(150),
    order_status VARCHAR(50)
);

CREATE TABLE order_items (
    order_item_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    FOREIGN KEY (order_id) REFERENCES customer_orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

INSERT INTO warehouses (warehouse_name, location) VALUES
('Dallas Main Warehouse', 'Dallas, TX'),
('Houston Distribution Center', 'Houston, TX');

INSERT INTO products (product_name, sku, category) VALUES
('Wireless Keyboard', 'KB100', 'Electronics'),
('Wireless Mouse', 'MS200', 'Electronics'),
('Office Chair', 'CH300', 'Furniture');

INSERT INTO inventory (product_id, warehouse_id, quantity) VALUES
(1, 1, 150),
(2, 1, 200),
(3, 2, 75);

INSERT INTO customer_orders
(customer_name, customer_email, order_status) VALUES
('John Smith', 'john@example.com', 'Processing'),
('Sarah Johnson', 'sarah@example.com', 'Shipped'),
('Michael Brown', 'michael@example.com', 'Pending');

INSERT INTO order_items (order_id, product_id, quantity) VALUES
(1, 1, 2),
(2, 2, 1),
(3, 3, 4);
