import pandas as pandas
df = pd.read_csv("Data.csv")
print("Number of transcations:", len(df))
print("Mean transaction price:", df["price"].mean())
#Print the largest sale:
print("Largest transaction:", df["Price"].max())