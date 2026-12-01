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
clean = df.drop_duplicates().copy()
clean['country'] = clean.country.str.strip().str.upper()
invalid = clean.email.isna() | (clean.monthly_charge < 0) | ~clean.country.isin(['PL','DZ','FR'])
clean.loc[invalid].to_csv(root/'quarantine.csv',index=False)
valid = clean.loc[~invalid]
valid.to_csv(root/'clean.csv',index=False)
assert valid.customer_id.is_unique and valid.email.notna().all()
result = pd.DataFrame({'metric':['input rows','duplicate rows removed','quarantined rows','valid rows'],'count':[len(df),len(df)-len(clean),int(invalid.sum()),len(valid)]})
assert len(df)==sum(result['count'].iloc[1:])
result.plot.bar(x='metric',y='count',legend=False)
result.to_csv(root/"results.csv",index=False)
plt.tight_layout()
plt.savefig(root/"chart.png",dpi=150)
print(result.to_string(index=False))
