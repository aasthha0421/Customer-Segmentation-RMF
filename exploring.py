import pandas as pd

orders = pd.read_csv('raw-data/olist_orders_dataset.csv')
customers = pd.read_csv('raw-data/olist_customers_dataset.csv')
order_items = pd.read_csv('raw-data/olist_order_items_dataset.csv')
products = pd.read_csv('raw-data/olist_products_dataset.csv')
sellers = pd.read_csv('raw-data/olist_sellers_dataset.csv')
reviews = pd.read_csv('raw-data/olist_order_reviews_dataset.csv')
payments = pd.read_csv('raw-data/olist_order_payments_dataset.csv')

orders.head()
orders.info()
orders.isnull().sum()

#  MEANING
# orders.isnull().sum() === Step-by-step gossip:
# isnull() → marks missing values as True
# .sum() → counts those True values
# 👉 Final result: Number of missing values in each column


################################ INSIGHTS ONE#######################################################################

#  The dataset contains 99,441 records and 8 columns
# All columns are of type string, including timestamps (need conversion)
# Several columns contain missing values, especially delivery-related fields
# Missing delivery dates indicate:
# incomplete orders
# cancelled transactions
# or ongoing deliveries

# 👉 This suggests data cleaning + filtering is required before analysis

 ########################################################


orders.columns
print(orders['order_status'].value_counts())   # meaning of this line orders['order_status'] → selects that column
# .value_counts() → counts each unique value, value_counts():  Returns frequency distribution of categorical data.
# Helps identify dominant categories and anomalies, Useful for understanding class imbalance




# When you write:

# orders['order_status'].value_counts()
# 👉 In a Jupyter notebook, it shows output automatically
# 👉 In a .py file, it shows nothing

# ✅ FIX (this will work immediately)

# Change your line to:
# print(orders['order_status'].value_counts())



####################CALCULATION ON ORDERS DATASET  ##########################
# formula we used “How do you calculate delivery success rate? Delivery success rate = (Delivered Orders / Total Orders) × 100
# Failure rate = (Non-delivered / Total) × 100  
total_orders = len(orders)
delivered_orders = orders[orders['order_status'] == 'delivered'].shape[0]

not_delivered_percentage = ((total_orders - delivered_orders) / total_orders) * 100

print(f"Not delivered percentage: {not_delivered_percentage:.2f}%")


# Now let’s go deeper into why orders fail. A few rows where: order is NOT delivered, timestamps might be missing, 👀status could be:shipped , canceled, processing
print(orders[orders['order_status'] != 'delivered'].head())