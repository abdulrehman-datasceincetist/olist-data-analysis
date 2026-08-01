import pandas as pd
import numpy as np
import os
final_df={
    "customers":"olist_customers_dataset.csv",
    "geolocation":"olist_geolocation_dataset.csv",
    "items":"olist_order_items_dataset.csv",
    "payments":"olist_order_payments_dataset.csv",
    "reviews":"olist_order_reviews_dataset.csv","orders":"olist_orders_dataset.csv",
    "products":"olist_products_dataset.csv",
    "seller":"olist_sellers_dataset.csv",
    "category":"product_category_name_translation.csv"}
dfs={}
for name,path in final_df.items():
    dfs[name]=pd.read_csv(path)


    





















