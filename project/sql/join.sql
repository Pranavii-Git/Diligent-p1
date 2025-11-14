SELECT
    c.customer_name,
    p.product_name,
    oi.qty,
    oi.unit_price,
    (oi.qty * oi.unit_price) AS total_amount,
    pay.payment_status,
    o.order_date
FROM customers AS c
JOIN orders AS o ON o.customer_id = c.customer_id
JOIN order_items AS oi ON oi.order_id = o.order_id
JOIN products AS p ON p.product_id = oi.product_id
LEFT JOIN payments AS pay ON pay.order_id = o.order_id
ORDER BY o.order_date DESC
LIMIT 20;

