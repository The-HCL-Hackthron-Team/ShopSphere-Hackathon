USE ShopSphere_Ecommerce_DB;
-- One row per order. Totals are summed first so joins never double count.
CREATE OR REPLACE VIEW v_order_summary AS
SELECT o.order_id, o.source_system, o.order_date, o.order_status, o.customer_id, c.city,
       i.order_amount, p.paid_amount, IFNULL(p.payment_rows,0) AS payment_rows,
       IFNULL(d.delivery_rows,0) AS delivery_rows, IFNULL(d.delivered_rows,0) AS delivered_rows
FROM Orders o
JOIN (SELECT order_id, SUM(quantity*unit_price) AS order_amount
      FROM Order_Items GROUP BY order_id) i ON i.order_id=o.order_id
LEFT JOIN Customers c ON c.customer_id=o.customer_id
LEFT JOIN (SELECT order_id, COUNT(*) AS payment_rows,
           SUM(CASE WHEN payment_status='SUCCESS' THEN payment_amount ELSE 0 END) AS paid_amount
           FROM Payments GROUP BY order_id) p ON p.order_id=o.order_id
LEFT JOIN (SELECT order_id, COUNT(*) AS delivery_rows,
           SUM(delivery_status='DELIVERED') AS delivered_rows
           FROM Deliveries GROUP BY order_id) d ON d.order_id=o.order_id;
