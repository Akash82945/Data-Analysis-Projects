import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from dashboard import load_data, render_dashboards, VISUALS

# 1. Folders setup karna taaki error na aaye
VISUALS.mkdir(parents=True, exist_ok=True)

# 2. Cleaned Data Load karna
# Agar aapka data path thoda alag hai toh yahan badal sakte hain
try:
    df = load_data()
    df['OrderDate'] = pd.to_datetime(df['OrderDate'])
except FileNotFoundError:
    print("Error: 'data/Clean_sales.csv' nahi mili! Pehle cleaning script run karein.")
    exit()
    
# Style setting for professional look
plt.style.use('ggplot')
colors_palette = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd', '#8c564b']

print("📈 Graphs generate ho rahe hain, kripya thoda intezar karein...")

# --- CHART 1: Revenue by Category (Bar Chart) ---
plt.figure(figsize=(10, 6))
category_revenue = df.groupby('Category')['Final Amount'].sum().sort_values(ascending=False)
category_revenue.plot(kind='bar', color=colors_palette[:len(category_revenue)], edgecolor='black')
plt.title('Total Revenue by Product Category', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Category', fontsize=12)
plt.ylabel('Revenue (INR)', fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(VISUALS / '01_Revenue_by_Category.png', dpi=300)
plt.close()

# --- CHART 2: Monthly Revenue Trend (Line Chart) ---
plt.figure(figsize=(12, 6))
df['Month'] = df['OrderDate'].dt.to_period('M')
monthly_revenue = df.groupby('Month')['Final Amount'].sum()
monthly_revenue.index = monthly_revenue.index.strftime('%b %Y')

plt.plot(monthly_revenue.index, monthly_revenue.values, marker='o', linestyle='-', color='#d62728', linewidth=2.5)
plt.title('Monthly Revenue Trend Growth', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Months', fontsize=12)
plt.ylabel('Revenue (INR)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig(VISUALS / '02_Monthly_Revenue_Trend.png', dpi=300)
plt.close()

# --- CHART 3: Revenue Share by Category (Pie Chart) ---
plt.figure(figsize=(8, 8))
plt.pie(category_revenue, labels=category_revenue.index, autopct='%1.1f%%', 
        startangle=140, colors=colors_palette, wedgeprops={'edgecolor': 'white', 'linewidth': 1})
plt.title('Percentage Revenue Share by Category', fontsize=14, fontweight='bold', pad=15)
plt.tight_layout()
plt.savefig(VISUALS / '03_Revenue_Share_by_Category.png', dpi=300)
plt.close()

# --- CHART 4: Top Customers (Horizontal Bar Chart) ---
plt.figure(figsize=(10, 6))
top_customers = df.groupby('CustomerID')['Final Amount'].sum().sort_values(ascending=False).head(10)
top_customers.plot(kind='barh', color='#2ca02c', edgecolor='black').invert_yaxis() # Top customer sabse upar dikhane ke liye
plt.title('Top 10 Customers by Revenue Contribution', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Total Spent (INR)', fontsize=12)
plt.ylabel('Customer ID', fontsize=12)
plt.tight_layout()
plt.savefig(VISUALS / '04_Top_10_Customers.png', dpi=300)
plt.close()


# Shared executive and detailed dashboards; both scripts use the same KPIs.
render_dashboards(df)
print('Saved executive and detailed dashboards in', VISUALS)

