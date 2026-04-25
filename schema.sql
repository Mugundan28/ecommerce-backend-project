CREATE DATABASE ecommerce_db;
USE ecommerce_db;

----- Users Table ----- 
CREATE TABLE users(
user_id INT PRIMARY KEY AUTO_INCREMENT ,
name VARCHAR(100),
email VARCHAR(100) UNIQUE
);

---- Product Table -----
CREATE TABLE products (
    product_id INT PRIMARY KEY AUTO_INCREMENT,
    product_name VARCHAR(100),
    price DECIMAL(10,2),
    stock INT
);

----- Orders Table ------
CREATE TABLE orders (
    order_id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT,
    order_date DATE,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

------- Order Items Table -----
CREATE TABLE order_items (
    item_id INT PRIMARY KEY AUTO_INCREMENT,
    order_id INT,
    product_id INT,
    quantity INT,
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);




