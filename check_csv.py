import pandas as pd

df = pd.read_csv("data/mobiles_india.csv")
print("\n--- First 5 rows ---")
print(df.head())

print("\n--- Column Names ---")
print(df.columns.tolist())