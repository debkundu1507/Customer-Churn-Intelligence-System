SELECT
ROUND(
SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)
*100.0/COUNT(*),
2
) AS churn_rate
FROM customers;


SELECT
Contract,
COUNT(*) AS customers,
ROUND(
SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)
*100.0/COUNT(*),
2
) AS churn_rate
FROM customers
GROUP BY Contract
ORDER BY churn_rate DESC;

SELECT
InternetService,
COUNT(*) AS customers,
ROUND(
SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)
*100.0/COUNT(*),
2
) AS churn_rate
FROM customers
GROUP BY InternetService;

SELECT
Churn,
ROUND(AVG(MonthlyCharges),2) AS avg_monthly_revenue,
ROUND(AVG(TotalCharges),2) AS avg_total_revenue
FROM customers
GROUP BY Churn;

