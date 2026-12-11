SELECT p.category
FROM transactions t
JOIN products p ON p.product_id = t.product_id
GROUP BY p.category
HAVING SUM(CASE WHEN t.quantity >= 3 THEN t.total_amount ELSE 0 END)
    > 0.5 * SUM(t.total_amount )
