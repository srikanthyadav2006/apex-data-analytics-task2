-- Top 5 Products by Sales

SELECT "Product Name", SUM(Sales) AS Total_Sales
FROM superstore
GROUP BY "Product Name"
ORDER BY Total_Sales DESC
LIMIT 5;

-- Top Regions by Profit

SELECT Region, SUM(Profit) AS Total_Profit
FROM superstore
GROUP BY Region
ORDER BY Total_Profit DESC;

-- Monthly Sales Trend

SELECT "Order Month", SUM(Sales) AS Monthly_Sales
FROM superstore
GROUP BY "Order Month"
ORDER BY "Order Month";

-- Category Wise Sales

SELECT Category, SUM(Sales) AS Total_Sales
FROM superstore
GROUP BY Category
ORDER BY Total_Sales DESC;

-- Average Discount by Segment

SELECT Segment, AVG(Discount) AS Avg_Discount
FROM superstore
GROUP BY Segment;