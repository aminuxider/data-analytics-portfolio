# Data Quality Automation

Independent, AI-assisted portfolio demonstration using synthetic data, not employer records.

## Run
`pip install -r requirements.txt` then `python analysis.py`. SQL runs in SQLite.

## Results
```
metric,count
input rows,2050
duplicate rows removed,50
quarantined rows,150
valid rows,1850
```

![Analysis chart](chart.png)

## Recommendation
Quarantine incomplete or invalid records rather than inventing values; investigate source-system validation.

## Power BI build guide
Import data.csv as Data (for quality project use clean.csv). Create a table or bar chart using the fields in results.csv; add the following measure(s). This is a guide, not a native PBIX file.
```dax
Valid Rows = COUNTROWS(Data)
```

## Limitations
Synthetic sample; results are illustrative and cannot establish real business impact.
