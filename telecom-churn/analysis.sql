SELECT contract, COUNT(*) AS customers, AVG(1.0*churned) AS churn_rate FROM data GROUP BY contract ORDER BY churn_rate DESC;
