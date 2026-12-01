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
assert (df.revenue == df.active_subscribers*df.arpu).all()
result = df.groupby('month')[['revenue','active_subscribers']].sum().reset_index()
result['weighted_arpu'] = result.revenue/result.active_subscribers
result['growth'] = result.revenue.pct_change()
result.plot.line(x='month',y='revenue')
result.to_csv(root/"results.csv",index=False)
plt.tight_layout()
plt.savefig(root/"chart.png",dpi=150)
print(result.to_string(index=False))
