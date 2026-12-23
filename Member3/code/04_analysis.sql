USE ShopSphere_Ecommerce_DB;
-- Revenue rule: cancelled and returned orders are excluded
CREATE OR REPLACE VIEW v_sales AS
SELECT o.order_id, o.source_system, o.order_date, o.order_status, o.customer_id, c.city,
       p.product_id, p.product_name, p.category, i.quantity, i.quantity*i.unit_price AS amount
FROM Orders o
JOIN Order_Items i ON i.order_id=o.order_id
JOIN Products p ON p.product_id=i.product_id
LEFT JOIN Customers c ON c.customer_id=o.customer_id;
CREATE OR REPLACE VIEW v_revenue AS
SELECT * FROM v_sales WHERE order_status NOT IN ('CANCELLED','RETURNED');

-- 25 Orders by source
SELECT source_system, COUNT(*) AS orders FROM Orders GROUP BY source_system;
-- 26 Category sales and top 10 products
SELECT category, SUM(amount) AS sales FROM v_revenue GROUP BY category ORDER BY sales DESC;
SELECT product_id, product_name, SUM(quantity) AS units, SUM(amount) AS sales
FROM v_revenue GROUP BY product_id, product_name ORDER BY units DESC LIMIT 10;
-- 27 Top 10 customers
SELECT r.customer_id, c.customer_name, SUM(r.amount) AS value FROM v_revenue r
JOIN Customers c ON c.customer_id=r.customer_id
GROUP BY r.customer_id, c.customer_name ORDER BY value DESC LIMIT 10;
-- 28 Daily and monthly revenue
SELECT order_date, SUM(amount) AS revenue FROM v_revenue GROUP BY order_date ORDER BY order_date;
SELECT DATE_FORMAT(order_date,'%Y-%m') AS month, SUM(amount) AS revenue
FROM v_revenue GROUP BY month ORDER BY month;
-- 29 Payment methods and failed payments
SELECT payment_method, COUNT(*) AS payments, SUM(payment_amount) AS amount
FROM Payments GROUP BY payment_method;
SELECT * FROM Payments WHERE payment_status='FAILED';
-- 30 Cancelled orders and pending deliveries
SELECT * FROM Orders WHERE order_status='CANCELLED';
SELECT s.order_id, s.order_status FROM v_order_summary s
WHERE s.order_status NOT IN ('CANCELLED','RETURNED') AND s.delivered_rows=0;
-- 31 Delivered vs returned
SELECT order_status, COUNT(*) AS orders FROM Orders
WHERE order_status IN ('DELIVERED','RETURNED') GROUP BY order_status;
-- 32 City summary
SELECT c.city, COUNT(DISTINCT c.customer_id) AS customers,
       COUNT(DISTINCT r.order_id) AS orders, IFNULL(SUM(r.amount),0) AS sales
FROM Customers c LEFT JOIN v_revenue r ON r.customer_id=c.customer_id GROUP BY c.city;
-- 33 Low stock, high sales
SELECT p.product_id, p.product_name, p.stock_quantity, SUM(r.quantity) AS units
FROM Products p JOIN v_revenue r ON r.product_id=p.product_id
GROUP BY p.product_id, p.product_name, p.stock_quantity
HAVING p.stock_quantity<20 AND units>=10 ORDER BY units DESC;
-- 34 Repeat customers
SELECT customer_id, COUNT(*) AS orders FROM Orders WHERE customer_id IS NOT NULL
GROUP BY customer_id HAVING COUNT(*)>1 ORDER BY orders DESC;
-- 35 Payment differs from order amount
SELECT order_id, order_amount, paid_amount, order_amount-paid_amount AS difference
FROM v_order_summary WHERE paid_amount>0 AND ABS(order_amount-paid_amount)>0.01;
