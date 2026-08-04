import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv('sales_data.csv')
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.month

plt.style.use('seaborn-v0_8')

# 1. Sales by Product (Bar chart)
plt.figure(figsize=(10, 6))
sns.barplot(data=df, x='Product', y='Sales', hue='Region')
plt.title('Total Sales by Product and Region')
plt.ylabel('Sales ($)')
plt.savefig('sales_by_product.png')
plt.show()

# 2. Sales Trend over Time (Line chart)
monthly_sales = df.groupby(['Month', 'Product'])['Sales'].sum().unstack()
monthly_sales.plot(kind='line', figsize=(10, 6), marker='o')
plt.title('Monthly Sales Trend by Product')
plt.ylabel('Sales ($)')
plt.xlabel('Month')
plt.savefig('sales_trend.png')
plt.show()

# 3. Sales Heatmap by Product and Region
pivot = df.pivot_table(values='Sales', index='Product', columns='Region', aggfunc='sum')
sns.heatmap(pivot, annot=True, fmt='d', cmap='YlGnBu')
plt.title('Sales Heatmap: Product vs Region')
plt.savefig('sales_heatmap.png')
plt.show()

print("Static visualizations saved as PNG files.")
