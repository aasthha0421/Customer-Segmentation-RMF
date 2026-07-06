import pandas as pd
import os

os.makedirs('data/processed', exist_ok=True)
# This automatically creates the folder if it doesn’t exist

# Load data
orders = pd.read_csv('raw-data/olist_orders_dataset.csv')

# Convert to datetime
orders['order_purchase_timestamp'] = pd.to_datetime(orders['order_purchase_timestamp'])
orders['order_approved_at'] = pd.to_datetime(orders['order_approved_at'])
orders['order_delivered_carrier_date'] = pd.to_datetime(orders['order_delivered_carrier_date'])
orders['order_delivered_customer_date'] = pd.to_datetime(orders['order_delivered_customer_date'])
orders['order_estimated_delivery_date'] = pd.to_datetime(orders['order_estimated_delivery_date'])

# Create delivery time
orders['delivery_time'] = (
    orders['order_delivered_customer_date'] - orders['order_purchase_timestamp']
).dt.days

# Late delivery flag
orders['is_late'] = (
    orders['order_delivered_customer_date'] > orders['order_estimated_delivery_date']
)

# Filter delivered orders
orders_clean = orders[orders['order_status'] == 'delivered']

print(orders_clean.head())

orders_clean.to_csv('data/processed/orders_clean.csv', index=False)
# Take my cleaned data and save it as a CSV file inside the data/processed folder.