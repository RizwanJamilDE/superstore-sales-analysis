import pandas as pd
import sqlite3
df = pd.read_csv("clean_train.csv")
conn = sqlite3.connect("Project1.db")
df.to_sql("train_clean" , conn, if_exists="replace" , index=False)
print ("Database me save ho gya")
print("Total rows", len(df))
