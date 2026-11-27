use  ecommerce_db;
SELECT
    COUNT(*) AS total_records,
    SUM(Revenue) AS total_revenue,
    AVG(Revenue) AS average_transaction_value
FROM transactions;

-- top 10 product--
SELECT
    Description,
    SUM(Quantity) AS total_quantity
FROM transactions
GROUP BY Description
ORDER BY total_quantity DESC
LIMIT 10;

-- revenue by country
SELECT
    Country,
    ROUND(SUM(Revenue), 2) AS total_revenue
FROM transactions
GROUP BY Country
ORDER BY total_revenue DESC
LIMIT 10;
-- top 10 customer 
SELECT
    Customer_ID,
    ROUND(SUM(Revenue), 2) AS total_spent
FROM transactions
WHERE Customer_ID IS NOT NULL
GROUP BY Customer_ID
ORDER BY total_spent DESC
LIMIT 10;