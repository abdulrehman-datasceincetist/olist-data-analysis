import pandas as pd
from load_data import dfs


df_master = dfs["orders"].merge(dfs["items"], on="order_id", how="inner") \
                         .merge(dfs["payments"], on="order_id", how="inner") \
                         .merge(dfs["customers"], on="customer_id", how="inner") \
                         .merge(dfs["products"], on="product_id", how="left") \
                         .merge(dfs["seller"], on="seller_id", how="left") \
                         .merge(dfs["category"], on="product_category_name", how="left")\
                         .merge(dfs["reviews"], on="order_id", how="left")

print(f"✅ Master Merged Shape: {df_master.shape}")

# Save merged dataset for future use
df_master.to_csv("df_master.csv", index=False)
print("[INFO] df_master.csv saved successfully!")
print(df_master.head(2))
