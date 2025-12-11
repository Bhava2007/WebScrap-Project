import pandas as pd
import csv

df = pd.read_csv("books_output.csv")

mapping = {"One":1, "Two":2, "Three":3, "Four":4, "Five":5}
df["Rating"] = df["Rating"].map(mapping)

df["Price"] = df["Price"].astype(float)
df.columns = df.columns.str.strip()
df["Name"] = df["Name"].str.strip()

df["Name"] = df["Name"].str.replace('"', '', regex=False)

df.drop_duplicates(inplace=True)


df.to_csv(
    "Cleaned_Book.csv",
    index=False,
    quoting=csv.QUOTE_NONE,  
    escapechar='\\'           
)


