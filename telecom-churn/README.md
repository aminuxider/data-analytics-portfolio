# Telecom Churn

Independent, AI-assisted portfolio demonstration using synthetic data, not employer records.

## Run
`pip install -r requirements.txt` then `python analysis.py`. SQL runs in SQLite.

## Results
```
contract,customers,churn_rate
Annual,1461,0.12867898699520877
Monthly,2794,0.36506800286327845
Two-year,745,0.09798657718120805
```

![Analysis chart](chart.png)

## Recommendation
Compare churn by contract; investigate monthly plans before testing retention offers. Associations are not causal.

## Power BI build guide
Import data.csv as Data (for quality project use clean.csv). Create a table or bar chart using the fields in results.csv; add the following measure(s). This is a guide, not a native PBIX file.
```dax
Churn Rate = DIVIDE(SUM(Data[churned]), COUNTROWS(Data))
```

## Limitations
Synthetic sample; results are illustrative and cannot establish real business impact.
