SELECT month, SUM(revenue) AS revenue, SUM(active_subscribers) AS subscribers, 1.0*SUM(revenue)/SUM(active_subscribers) AS weighted_arpu FROM data GROUP BY month ORDER BY month;
