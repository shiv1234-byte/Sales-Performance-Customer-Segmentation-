# extract_clean.py
import sqlite3
import pandas as pd
from datetime import datetime
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# ----------------------------
# 1. Connect to SQLite database
# ----------------------------
conn = sqlite3.connect('retail.db')  # Make sure retail.db exists
query = """
SELECT c.customer_id, c.name, c.region, o.order_id, o.order_date, 
       o.product_id, o.quantity, o.price, 
       p.product_name, p.category
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
JOIN products p ON o.product_id = p.product_id;
"""
df = pd.read_sql_query(query, conn)
conn.close()

print("First few rows of data:")
print(df.head())

# ----------------------------
# 2. Prepare RFM metrics
# ----------------------------
df['order_date'] = pd.to_datetime(df['order_date'])
snapshot_date = df['order_date'].max() + pd.Timedelta(days=1)

rfm = df.groupby('customer_id').agg({
    'order_date': lambda x: (snapshot_date - x.max()).days,  # Recency
    'order_id': 'count',                                     # Frequency
    'price': 'sum'                                           # Monetary
}).rename(columns={
    'order_date':'Recency',
    'order_id':'Frequency',
    'price':'Monetary'
}).reset_index()

print("\nRFM table:")
print(rfm)

# ----------------------------
# 3. Scale the RFM data (simple standardization)
# ----------------------------
rfm_scaled = rfm[['Recency','Frequency','Monetary']]
rfm_scaled = (rfm_scaled - rfm_scaled.mean()) / rfm_scaled.std()

# ----------------------------
# 4. Apply K-Means clustering
# ----------------------------
kmeans = KMeans(n_clusters=3, random_state=42)
rfm['Cluster'] = kmeans.fit_predict(rfm_scaled)

print("\nRFM table with Cluster assignment:")
print(rfm)

# ----------------------------
# 5. Plot clusters
# ----------------------------
plt.figure(figsize=(8,6))
plt.scatter(rfm['Frequency'], rfm['Monetary'], c=rfm['Cluster'], cmap='viridis', s=100)
plt.xlabel('Frequency')
plt.ylabel('Monetary')
plt.title('Customer Segments (K-Means Clustering)')
plt.colorbar(label='Cluster')
plt.show()

# ----------------------------
# 6. Export to Excel for further reporting
# ----------------------------
with pd.ExcelWriter('customer_segments.xlsx') as writer:
    df.to_excel(writer, sheet_name='RawData', index=False)
    rfm.to_excel(writer, sheet_name='RFM_Clusters', index=False)

print("\nExcel file 'customer_segments.xlsx' created successfully!")
