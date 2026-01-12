SELECT Contract, AVG(Churn) AS Churn_Rate
FROM customer_churn
GROUP BY Contract;

SELECT Complaints, AVG(Churn) AS Churn_Rate
FROM customer_churn
GROUP BY Complaints;
