import pandas as pd
df = pd.read_csv("train.csv")
df = df.drop_duplicates()
df = df.dropna()
df.to_csv("clean_train.csv" , index=False)
print("Ho gaya! Saaf data ready hai")
print(df.head())