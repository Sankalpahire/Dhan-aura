
import pandas as pd

df = pd.read_json("all_data.json")
df = df[["date", "title", "type_of_transaction","category", "amount", "payment_method"]]
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
df = df.reset_index(drop=True)
df.to_csv("all_data.csv", index=False)
print(df)

