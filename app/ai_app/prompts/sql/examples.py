EXAMPLES = """
Question:
Show all customers from Pune.

SQL:
SELECT *
FROM customers
WHERE city='Pune';

--------------------------------

Question:
Show all pending orders.

SQL:
SELECT *
FROM orders
WHERE status='PENDING';

--------------------------------

Question:
Who purchased iPhone 16?

SQL:
SELECT c.name
FROM customers c
JOIN orders o
ON c.id=o.customer_id
JOIN order_items oi
ON oi.order_id=o.id
JOIN products p
ON p.id=oi.product_id
WHERE p.product_name='iPhone 16';
"""