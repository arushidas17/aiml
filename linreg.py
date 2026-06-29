import pandas as pd

df = pd.read_csv("data - Sheet1.csv", sep=",", engine="python")
print("Columns in CSV:")
print(df.columns)

print("\nFirst 5 rows:")
print(df.head())