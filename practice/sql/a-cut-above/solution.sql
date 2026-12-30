WITH priced AS (
  SELECT
    product_name,
    category,
    price,
    AVG(price) OVER (PARTITION BY category) AS avg_price
  FROM products
)
SELECT
    product_name,
    category,
    price,
    avg_price
FROM priced
WHERE price > avg_price
