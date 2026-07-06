import pandas as pd

# Load merged data
merged = pd.read_csv('data/processed/merged.csv')

# FIX datetime here 👇
merged['order_purchase_timestamp'] = pd.to_datetime(merged['order_purchase_timestamp'])

rfm = merged.groupby('seller_id').agg({
    'order_purchase_timestamp': 'max',
    'order_id': 'count',
    'revenue': 'sum'
}).reset_index()


rfm.columns = ['seller_id', 'last_order_date', 'frequency', 'monetary']


latest_date = merged['order_purchase_timestamp'].max()
rfm['recency'] = (latest_date - rfm['last_order_date']).dt.days


print(rfm.head())

#################################################################################
# 👉 We convert numbers → segments
# STEP 1: Create scores

rfm['R_score'] = pd.qcut(rfm['recency'], 4, labels=[4,3,2,1])
rfm['F_score'] = pd.qcut(rfm['frequency'], 4, labels=[1,2,3,4])
rfm['M_score'] = pd.qcut(rfm['monetary'], 4, labels=[1,2,3,4])
# 🧠 Meaning: Recency → lower is better → reversed scoring
# Frequency → higher is better
# Monetary → higher is better


# 💻 STEP 2: Combine scores
rfm['RFM_score'] = (
    rfm['R_score'].astype(str) +
    rfm['F_score'].astype(str) +
    rfm['M_score'].astype(str)
)
# 💥 Example: 444 → best seller 🔥  , 111 → worst seller 😬  

#####################################################################
# We convert it into: 🔥 Top Sellers, ⚠️ At Risk, 😴 Inactive, 🌱 New
def segment(row):
    if row['RFM_score'] == '444':
        return 'Top Seller'
    elif row['R_score'] >= 3 and row['F_score'] >= 3:
        return 'Loyal Seller'
    elif row['R_score'] <= 2 and row['F_score'] >= 3:
        return 'At Risk'
    elif row['F_score'] == 1:
        return 'Low Activity'
    else:
        return 'Others'

rfm['segment'] = rfm.apply(segment, axis=1)

# SEE DISTRIBUTION NOW : 🫖 This tells you: how many top sellers, how many risky sellers, how many inactive
print(rfm['segment'].value_counts())
# SAVE FINAL DATASET(USE IT IN TABLEAU)
rfm.to_csv('data/processed/rfm.csv', index=False)