CREATE DATABASE IF NOT EXISTS ShopSphere_Ecommerce_DB;
USE ShopSphere_Ecommerce_DB;

CREATE TABLE Customers (
  customer_id VARCHAR(20) PRIMARY KEY, customer_name VARCHAR(100), email VARCHAR(100),
  mobile_number VARCHAR(15), city VARCHAR(50), registration_date DATE);
CREATE TABLE Products (
  product_id VARCHAR(20) PRIMARY KEY, product_name VARCHAR(100), category VARCHAR(50),
  brand VARCHAR(50), unit_price DECIMAL(10,2), stock_quantity INT);
CREATE TABLE Orders (
  order_id VARCHAR(30) PRIMARY KEY, source_system VARCHAR(10) NOT NULL,
  source_order_id VARCHAR(20) NOT NULL, customer_id VARCHAR(20), order_date DATE,
  order_status VARCHAR(20),
  UNIQUE KEY uq_source (source_system, source_order_id),
  FOREIGN KEY (customer_id) REFERENCES Customers(customer_id));
CREATE TABLE Order_Items (
  order_id VARCHAR(30), product_id VARCHAR(20), quantity INT, unit_price DECIMAL(10,2),
  PRIMARY KEY (order_id, product_id),
  FOREIGN KEY (order_id) REFERENCES Orders(order_id),
  FOREIGN KEY (product_id) REFERENCES Products(product_id));
CREATE TABLE Payments (
  payment_id VARCHAR(20) PRIMARY KEY, order_id VARCHAR(30) NULL, order_reference VARCHAR(30),
  payment_date DATE, payment_method VARCHAR(30), payment_amount DECIMAL(10,2),
  payment_status VARCHAR(20),
  FOREIGN KEY (order_id) REFERENCES Orders(order_id));
CREATE TABLE Deliveries (
  delivery_id VARCHAR(20) PRIMARY KEY, order_id VARCHAR(30) NULL, order_reference VARCHAR(30),
  courier_partner VARCHAR(50), dispatch_date DATE, delivery_date DATE,
  delivery_status VARCHAR(20),
  FOREIGN KEY (order_id) REFERENCES Orders(order_id));
CREATE TABLE Load_State (
  table_name VARCHAR(30), row_key VARCHAR(80), row_hash CHAR(32),
  PRIMARY KEY (table_name, row_key));

CREATE INDEX ix_orders_date ON Orders(order_date);
CREATE INDEX ix_orders_status ON Orders(order_status);
CREATE INDEX ix_payments_status ON Payments(payment_status);
CREATE INDEX ix_delivery_status ON Deliveries(delivery_status);
