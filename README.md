# Data Analytics Portfolio

Mohamed El Amine Ider | Warsaw, Poland

Three AI-assisted independent practice projects exploring telecommunications analytics and data quality using Python, SQL and synthetic datasets. These are not employer projects or actual company results.

## Projects

| Project | Scope | Key finding |
|---|---|---|
| [Customer churn](telecom-churn/) | 5,000 simulated customers | Monthly contract churn: 36.5%, versus 12.9% annual and 9.8% two-year |
| [Revenue and KPIs](telecom-revenue/) | 12 months of simulated performance | June had the highest revenue: 234,275 simulated monetary units |
| [Data quality automation](data-quality-automation/) | 2,050 input records | 50 duplicates removed, 150 rows quarantined, 1,850 valid rows |

## Visualizations

### Customer churn
![Churn by contract](telecom-churn/chart.png)

### Revenue trends
![Monthly revenue](telecom-revenue/chart.png)

### Data quality
![Data quality results](data-quality-automation/chart.png)

## Reproduce the analysis

Open a project directory, install its dependencies with `python -m pip install -r requirements.txt`, then run `python analysis.py`. Each directory contains source data, SQL queries, results and project-specific documentation.

## Limitations

Synthetic data demonstrates analytical workflows, not real market behavior or causal effects. Power BI implementation guidance is provided in project documentation; native Power BI reports are not included.
