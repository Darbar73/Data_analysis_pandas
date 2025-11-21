import pandas as pd
import matplotlib.pyplot as plt
# This creates a dictionary that acts like an Excel sheet
data = {
    'Date': ['2024-01-01', '2024-01-02', '2024-01-02', '2024-01-03', '2024-01-03', '2024-01-04'],
    'Product': ['Laptop', 'Mouse', 'Keyboard', 'Laptop', 'Headphones', 'Mouse'],
    'Category': ['Electronics', 'Accessories', 'Accessories', 'Electronics', 'Audio', 'Accessories'],
    'Sales': [50000, 500, 800, 52000, 2000, 600],
    'Quantity': [2, 5, 3, 1, 10, 4]
}

# Create a DataFrame
df = pd.DataFrame(data)

print("--- Data Preview (First 5 Rows) ---")
print(df.head())

# We will find out total 'Sales' per 'Category' using groupby
category_sales = df.groupby('Category')['Sales'].sum()

print("\n--- Total Sales by Category ---")
print(category_sales)

# 3. Visualization (Create a Bar Chart)
plt.figure(figsize=(8, 5))
category_sales.plot(kind='bar', color='skyblue')

# Chart styling
plt.title('Total Sales by Category')
plt.xlabel('Category')
plt.ylabel('Sales (in Rupees)')
plt.xticks(rotation=0)
plt.grid(axis='y')

# Save the chart as an image
plt.savefig('sales_chart.png')
print("\n Success! Chart saved as 'sales_chart.png'.")

# Show the chart
plt.show()