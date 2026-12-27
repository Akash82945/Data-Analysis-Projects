import pandas as pd
import matplotlib.pyplot as plt
from dashboard import load_data, render_dashboards, VISUALS

VISUALS.mkdir(parents=True, exist_ok=True)
df = load_data()
print(df.columns)


# Category Revenue(for 1 Chart)
category_revenue = df.groupby('Category')['Final Amount'].sum().reset_index()


# Monthly Trend
df['OrderDate'] = pd.to_datetime(df['OrderDate'])
df = df.sort_values('OrderDate')
monthly_date = df.groupby(df['OrderDate'].dt.to_period('M'))['Final Amount'].sum().reset_index()
monthly_date['OrderDate'] = monthly_date['OrderDate'].astype(str)




# 1. Bar Chart: Category Revenue
cat_revn = df.groupby('Category')['Final Amount'].sum().reset_index()
plt.bar(
    cat_revn['Category'], 
    cat_revn['Final Amount'], 
    label='Category', 
    color='red', 
    edgecolor='black'
)
plt.title('Category wise Analysis.')
plt.xlabel('Product Category.')
plt.ylabel('Revenue (INR)')
plt.legend()
plt.grid(True, axis='y', linestyle='--')
plt.savefig(VISUALS / '01_Revenue_by_Category_Bar')
plt.close()


# 2. Monthly Revenue Trend
plt.plot(
    monthly_date['OrderDate'], 
    monthly_date['Final Amount'], 
    label='Months', 
    color='orange', 
    marker='o', 
    markersize=8
)
plt.title('Monthly Revenue Trend. (LINE)')
plt.xlabel('Months Name')
plt.ylabel('Revenue')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(VISUALS / '02_Monthly_Revenue_Trend_Line')
plt.close()


# 3. Revenue share by category 
plt.pie(
    category_revenue['Final Amount'], 
    autopct='%1.1f%%', 
    labels=category_revenue['Category'],
    startangle=90
)
plt.title('Revenue Share by Category.(PIE)')
plt.legend()

plt.tight_layout()
plt.savefig(VISUALS / '03_Revenue_Share_by_Category_Pie')
plt.close()


# 4. Top 5 Customer by Revenue(Bar);
plt.figure(figsize=(8, 5))
customer_revn = df.groupby('CustomerID')['Final Amount'].sum().reset_index().sort_values(by='Final Amount', ascending=False).head(5)
plt.bar(
    customer_revn['CustomerID'], 
    customer_revn['Final Amount'], 
    color='orange', 
    edgecolor='black'
)
plt.title("Top 5 Customer.")
plt.xlabel('Revenue')
plt.ylabel('Revenue ID')
plt.tight_layout()
plt.grid(True)
plt.xticks(rotation=30)
plt.savefig(VISUALS / '04_Top_5_Customers')
plt.close()
plt.close() 



# 5. Quantity Sold by Category (BAR)
plt.figure(figsize=(8, 5))
quantity_sold = df.groupby('Category')['Quantity'].sum().reset_index()
plt.bar(
    quantity_sold['Category'], 
    quantity_sold['Quantity'], 
    label='Category', 
    color='pink', 
    edgecolor='black'
)
plt.title('Quantity Sold by Category. (BAR)')
plt.xlabel('Category')
plt.ylabel('Quantity')
plt.grid(True, axis='y', linestyle='--')
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(VISUALS / '05_Quantity_sold_by_Category')
plt.close()
plt.close() 



# 06. Order Amount Distribution
fig, (ax_box, ax_hist) = plt.subplots(2, sharex=True, gridspec_kw={'height_ratios':(.15,.85)}, figsize=(8,6))
ax_box.boxplot(df['Final Amount'].dropna(), vert=False)
ax_box.set_title('Order Amount Distribution Analysis')
ax_box.axis('off')

ax_hist.hist(
    df['Final Amount'], 
    bins=20, 
    color='skyblue', 
    edgecolor='black'
)
ax_hist.set_xlabel('Order Amount (INR)')
ax_hist.set_ylabel('Number of orders')
ax_hist.grid(True)
plt.tight_layout()
plt.savefig(VISUALS / '06_Order_Amount_Distribution')
plt.close()






# Shared reporting module replaces the former basic composite chart.
render_dashboards(df)
print('Saved executive and detailed dashboards in', VISUALS)

