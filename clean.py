import polars as pl

df = pl.read_csv("data/data.csv")

df = (
    df.unique()
    .drop_nulls()
    .with_columns([
        # Nettoyage titre
        pl.col("title")
        .str.strip_chars()
        .str.to_lowercase()
        .alias("title"),

        # Nettoyage prix robuste
        pl.col("price")
        .str.replace_all(r"[^\d.]", "")   # Supprime Â, £, espaces, etc.
        .cast(pl.Float32)
        .alias("price"),

        pl.col("availability")
        .str.contains("In stock")    
        # .cast(pl.Boolean)
        .alias("availability"),

    ])
)

df.write_csv("data/data_clean.csv")