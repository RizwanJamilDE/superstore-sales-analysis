import pandas as pd
import sqlite3
conn = sqlite3.connect("project1.db")
df = pd.read_sql('Select Category , Sum(Sales) as Total_Sales FROM train_clean GROUP BY Category' , conn)
print(df)

