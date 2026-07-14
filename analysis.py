import pandas as pandas
df = pd.read_csv("Data.csv")
print("Number of transcations:", len(df))
print("Mean transaction price:", df["price"].mean())
#Print the largest sale:
print("Largest transaction:", df["Snacks"].max())
print("Im gonna go home and eat snacks":, df ["Snacks"].max())