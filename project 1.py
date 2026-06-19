import pandas as pd

from matplotlib import pyplot as plt


# Load dataset
dataframe = pd.read_csv('large_messy_ecommerce_data.csv')

"""
========= Drop row for missing critical identifier ==========
"""
dataframe = dataframe.dropna(subset=['Order_ID'])

"""
=========== Filling missing text customer ===========
"""
dataframe['Customer_Name'] = dataframe['Customer_Name'].fillna('unknown_customer')

"""
======= Clean text numbers and convert to numeric float FIRST =============
"""
# We must clean the text characters out before we can calculate math like .median()
dataframe['Price'] = dataframe['Price'].astype(str).str.replace('$', '', regex=False).str.strip()
dataframe['Price'] = pd.to_numeric(dataframe['Price'], errors='coerce')

"""
========= Now calculate medians correctly with () ==================
"""
median_price = dataframe['Price'].median()
dataframe['Price'] = dataframe['Price'].fillna(median_price)

# Force Quantity to numeric first to handle the bound method strings safely
dataframe['Quantity_Sold'] = pd.to_numeric(dataframe['Quantity_Sold'], errors='coerce')
median_quantity = dataframe['Quantity_Sold'].median()
dataframe['Quantity_Sold'] = dataframe['Quantity_Sold'].fillna(median_quantity)

"""
========= Text date to date object (Using format='mixed') ==================
"""
# 'mixed' handles multiple text date patterns automatically
dataframe['Order_Date'] = pd.to_datetime(dataframe['Order_Date'], format='mixed', errors='coerce')
date_cols = ['Order_Date']
dataframe[date_cols] = dataframe[date_cols].ffill().bfill()

"""
======== Clean up text category (Keep internal spaces for nice charts) ====================
"""
dataframe['Category'] = dataframe['Category'].astype(str).str.lower().str.strip()
dataframe['Category'] = dataframe['Category'].str.replace('/', '_')

"""
======== Checking and dropping duplicates explicit to Order_ID =====
"""
# Drop duplicates based on Order_ID so residual system anomalies are caught
print(f'Duplicated Order IDs found: {dataframe["Order_ID"].duplicated().sum()}')
dataframe = dataframe.drop_duplicates(subset=['Order_ID'], keep='first')

"""
========== KEEP rows where quantity and price are greater than zero =====
"""
# Change '==' to '>' to preserve your actual financial records
dataframe = dataframe[(dataframe['Quantity_Sold'] > 0) & (dataframe['Price'] > 0)]

"""
======= Reset index ===============================
"""
dataframe = dataframe.reset_index(drop=True)

print("\n🚀 Data cleaning complete! Final row count:", len(dataframe))
print(dataframe.head())

# Calculate total line revenue
#dataframe['Total_Revenue'] = dataframe['Price'] * dataframe['Quantity_Sold']

# See overall business metrics
#print(f"Total Cleaned Orders: {len(dataframe)}")
#print(f"Total Business Revenue: ${dataframe['Total_Revenue'].sum():,.2f}")
#print(f"Average Order Value: ${dataframe['Total_Revenue'].mean():,.2f}")
#save = dataframe.to_csv('clean2.csv')

# 1. Assuming your clean DataFrame is named 'dataframe'
# Calculate line-item total revenue
dataframe['Total_Revenue'] = dataframe['Price'] * dataframe['Quantity_Sold']

# 2. Aggregate sales revenue across each category, sorting highest to lowest
category_sales = dataframe.groupby('Category')['Total_Revenue'].sum().sort_values(ascending=False)

# 3. Initialize a professional-sized canvas
plt.figure(figsize=(10, 5.5))

# Executive color palette
colors = ['#1a446c', '#2b5c8f', '#4682b4', '#7baed2']

# CRUCIAL: Make sure "bars =" is written here at the start of the line!
bars = plt.barh(category_sales.index.str.title(), category_sales.values, color=colors, edgecolor='#404040', height=0.6)
# Title and Axis Configuration
plt.title('Total Revenue Contribution by Product Category', fontsize=14, fontweight='bold', pad=20, color='#222222')
plt.xlabel('Revenue (USD)', fontsize=11, labelpad=12, fontweight='semibold', color='#333333')
plt.ylabel('Product Category', fontsize=11, fontweight='semibold', color='#333333')


# Add subtle background grid lines on the horizontal axis
plt.grid(axis='x', linestyle='--', alpha=0.5, color='#b0b0b0')

# Attach currency data labels onto the end of each bar
for bar in bars:
    width = bar.get_width()
    # Format dynamically as currency (e.g., $1,794,344.38)
    currency_label = f"${width:,.2f}"

    plt.text(width + (category_sales.max() * 0.01), bar.get_y() + bar.get_height() / 2, currency_label,
             va='center', ha='left', fontsize=10, fontweight='bold', color='#2c3e50')

# Pad the X-axis limit so labels are safely bounded inside the frame
plt.xlim(0, category_sales.max() * 1.15)

# Adjust padding automatically
plt.tight_layout()

# Save high-resolution version for your portfolio deck
plt.savefig('chart_1_category_revenue.png', dpi=300)
#plt.show()
# 1. Assuming your clean DataFrame is named 'dataframe'
# Ensure your 'Total_Revenue' column exists
dataframe['Total_Revenue'] = dataframe['Price'] * dataframe['Quantity_Sold']

# 2. Group by customer names, sum their total spend, and extract the Top 5
top_customers = dataframe.groupby('Customer_Name')['Total_Revenue'].sum().sort_values(ascending=False).head(5)

# 3. Initialize a clean, professional canvas size
plt.figure(figsize=(9, 5.5))

# Elegant financial emerald green palette
colors_customer = ['#1b5e20', '#2e7d32', '#4caf50', '#81c784', '#a5d6a7']

# Plot the vertical columns
# CRUCIAL: We assign this immediately to the variable 'bars' at the start of the line!
bars = plt.bar(top_customers.index, top_customers.values, color=colors_customer, edgecolor='#333333', width=0.55)

# Title, Labels, and Visual Styling
plt.title('Top 5 Premium Customers by Total Spend', fontsize=14, fontweight='bold', pad=20, color='#222222')
plt.ylabel('Total Spend (USD)', fontsize=11, fontweight='semibold', color='#333333')
plt.xlabel('Customer Name', fontsize=11, fontweight='semibold', color='#333333')

# Clean up formatting of the background grid (Y-axis gridlines only)
plt.grid(axis='y', linestyle='--', alpha=0.5, color='#b0b0b0')

# 4. Loop through the columns and paste currency strings on top of each vertical column
for bar in bars:
    yval = bar.get_height()
    # Format dynamically as currency (e.g., $1,338,666.99)
    currency_label = f"${yval:,.2f}"

    # Place text slightly above the bar peak (+ 2% of maximum value for uniform padding)
    plt.text(bar.get_x() + bar.get_width() / 2, yval + (top_customers.max() * 0.02), currency_label,
             va='bottom', ha='center', fontsize=9.5, fontweight='bold', color='#2c3e50')

# Extend the Y-axis height slightly so the currency strings don't touch the top ceiling frame
plt.ylim(0, top_customers.max() * 1.15)

# Clean structural layouts
plt.tight_layout()

# Save the second asset into your project folder
plt.savefig('chart_2_top_customers.png', dpi=300)
# Display the visualization output
plt.show()
# 1. Assuming your clean DataFrame is named 'dataframe'
# Aggregate total physical units sold per product category
category_units = dataframe.groupby('Category')['Quantity_Sold'].sum().sort_values(ascending=False)

# 2. Initialize a perfectly square canvas for proportional distribution
plt.figure(figsize=(6.5, 6.5))

# Contrast corporate palette
colors_donut = ['#ff7f0e', '#1f77b4', '#2ca02c', '#d62728']

# Explode the 1st slice (the highest volume category) by 0.05 to pop it out
explode = (0.05, 0, 0, 0)

# 3. Plot the base pie structure
plt.pie(category_units.values,
        labels=category_units.index.str.title(),
        autopct='%1.1f%%',
        startangle=90,
        colors=colors_donut,
        pctdistance=0.75,
        explode=explode,
        textprops={'fontsize': 11, 'fontweight': 'semibold', 'color': '#222222'})

# 4. HOLLOW OUT THE CENTER: Add a solid white circle at the absolute center coordinates
centre_circle = plt.Circle((0, 0), 0.60, fc='white')
fig = plt.gcf()
fig.gca().add_artist(centre_circle)

# Chart Header Details
plt.title('Distribution of Total Units Sold by Category', fontsize=14, fontweight='bold', pad=20, color='#222222')
plt.tight_layout()

# Save the final high-resolution visual into your project folder
plt.savefig('chart_3_category_distribution.png', dpi=300)

# Display the visualization output
plt.show()