
-- SALES DATA ANALYSIS
-- Dataset: Sample Superstore
-- Database: MySQL

-- 1. Total Sales
SELECT SUM(Sales) AS Total_Sales
FROM superstore;

-- 2. Total Profit
SELECT SUM(Profit) AS Total_Profit
FROM superstore;

-- 3. Sales by Category
SELECT Category,
       SUM(Sales) AS Total_Sales
FROM superstore
GROUP BY Category
ORDER BY Total_Sales DESC;

-- 4. Profit by Region
SELECT Region,
       SUM(Profit) AS Total_Profit
FROM superstore
GROUP BY Region
ORDER BY Total_Profit DESC;

-- 5. Top 10 Products
SELECT `Product Name`,
       SUM(Sales) AS Total_Sales
FROM superstore
GROUP BY `Product Name`
ORDER BY Total_Sales DESC
LIMIT 10;

-- 6. Customer Segment Analysis
SELECT Segment,
       SUM(Sales) AS Total_Sales,
       SUM(Profit) AS Total_Profit
FROM superstore
GROUP BY Segment;

-- 7. Monthly Sales Analysis
SELECT YEAR(`Order Date`) AS Year,
       MONTH(`Order Date`) AS Month,
       SUM(Sales) AS Monthly_Sales
FROM superstore
GROUP BY YEAR(`Order Date`),
         MONTH(`Order Date`)
ORDER BY Year, Month;

-- 8. Top 10 Customers
SELECT `Customer Name`,
       SUM(Sales) AS Total_Sales
FROM superstore
GROUP BY `Customer Name`
ORDER BY Total_Sales DESC
LIMIT 10;

-- 9. Average Discount by Category
SELECT Category,
       AVG(Discount) AS Average_Discount
FROM superstore
GROUP BY Category;

-- 10. Loss-Making Products
SELECT `Product Name`,
       SUM(Profit) AS Total_Profit
FROM superstore
GROUP BY `Product Name`
HAVING SUM(Profit) < 0
ORDER BY Total_Profit;
