import pandas as pd
import os
os.makedirs('data/processed', exist_ok=True)


# Load cleaned data
orders = pd.read_csv('data/processed/orders_clean.csv')

# Load other datasets
order_items = pd.read_csv('raw-data/olist_order_items_dataset.csv')
sellers = pd.read_csv('raw-data/olist_sellers_dataset.csv')
reviews = pd.read_csv('raw-data/olist_order_reviews_dataset.csv')

# Merge
merged = orders.merge(order_items, on='order_id', how='left')
merged = merged.merge(sellers, on='seller_id', how='left')
merged = merged.merge(reviews, on='order_id', how='left')

# Revenue
merged['revenue'] = merged['price'] + merged['freight_value']

print(merged.shape)
merged.to_csv('data/processed/merged.csv', index=False)
# OUTPUT 
# Rows: 110,840  Columns: 26   WHY ROWS INCREASED?
# Each row now represents:
# 1 product inside an order + seller + review + delivery info




# ROUGH IDEA FOR THIS FILE IS: One order = can have multiple products

# Example:
# Order A → 1 product → 1 row  
# Order B → 3 products → 3 rows  👉 So when you merge:
# orders × items = more rows