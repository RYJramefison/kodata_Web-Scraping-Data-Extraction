import polars as pl 
import matplotlib.pyplot as plt 

df = pl.read_csv("data/data_clean.csv")

# Prix moyen
avg = df.select(
    pl.col("price").mean()
).item()

# Top categories
top = (
    df.group_by("category")
    .agg(pl.len().alias("count"))
    .sort("count", descending=True)
)

# Visualisation
plt.bar(top["category"], top["count"])
plt.title("Top Category")
plt.show()