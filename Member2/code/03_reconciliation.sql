USE ShopSphere_Ecommerce_DB;
CREATE OR REPLACE VIEW v_reconciliation AS
SELECT order_id AS reference, 'NO_PAYMENT_RECORD' AS issue, order_amount, paid_amount
FROM v_order_summary WHERE payment_rows=0
UNION ALL
SELECT order_reference, 'PAYMENT_WITHOUT_ORDER', NULL, payment_amount
FROM Payments WHERE order_id IS NULL
UNION ALL
SELECT order_id, 'AMOUNT_MISMATCH', order_amount, paid_amount
FROM v_order_summary WHERE paid_amount>0 AND ABS(order_amount-paid_amount)>0.01
UNION ALL
SELECT order_id, 'CANCELLED_BUT_PAID', order_amount, paid_amount
FROM v_order_summary WHERE order_status='CANCELLED' AND paid_amount>0
UNION ALL
SELECT order_id, 'PAID_NO_DELIVERY_RECORD', order_amount, paid_amount
FROM v_order_summary WHERE paid_amount>0 AND delivery_rows=0 AND order_status<>'CANCELLED'
UNION ALL
SELECT order_id, 'CANCELLED_BUT_DELIVERED', order_amount, paid_amount
FROM v_order_summary WHERE order_status='CANCELLED' AND delivered_rows>0;

SELECT issue, COUNT(*) AS total FROM v_reconciliation GROUP BY issue;
SELECT * FROM v_reconciliation ORDER BY issue, reference;
