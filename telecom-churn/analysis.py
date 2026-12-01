from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import sqlite3
root = Path(__file__).resolve().parent
df = pd.read_csv(root/"data.csv")
with sqlite3.connect(":memory:") as con:
    df.to_sql("data",con,index=False)
    pd.read_sql_query((root/"analysis.sql").read_text(),con).to_csv(root/"sql_results.csv",index=False)
result = df.groupby('contract').agg(customers=('customer_id','size'),churn_rate=('churned','mean')).reset_index()
assert df.customer_id.is_unique
result.plot.bar(x='contract',y='churn_rate',legend=False)
result.to_csv(root/"results.csv",index=False)
plt.tight_layout()
plt.savefig(root/"chart.png",dpi=150)
print(result.to_string(index=False))
