# 1K E-Commerce Data Cleaning & Analytics Pipeline

## 📌 Project Overview
This project showcases an enterprise-scale data cleansing and visualization pipeline built with **Python, Pandas, and Matplotlib**. The script processes **1000 rows** of raw, highly corrupted e-commerce transaction data, resolves structural inconsistencies, handles extensive null entries, and outputs executive-ready business insights in under one second.

## 🛠️ The Data Challenges Resolved
The raw dataset contained thousands of simulated system errors designed to mirror real-world data corruption:
* **Missing Identifiers:** Dropped structural anomalies missing critical `Order_ID` markers.
* **Text-to-Numeric Corruption:** Stripped text characters, whitespaces, and currency symbols (`$`) from financial columns before converting data types.
* **String Logic Flags:** Safely intercepted and imputed calculation breaks like string methods hidden inside numerical data metrics.
* **Mixed Date Formats:** Automatically parsed and aligned fragmented dates spread across 4 distinct text formatting patterns into a standardized datetime index.

## 📊 Visualized Business Insights

### 1. Macro Revenue Contribution
Shows which product segment generates the highest top-line revenue for the business.
![Category Revenue](chart_1_category_revenue.png)

### 2. High-Value Customer Retention
Identifies premium accounts driving maximum transactional sales value.
![Top Customers](chart_2_top_customers.png)

### 3. Inventory Warehouse Distribution
Highlights physical product movement shares across logistics operations.
![Category Distribution](chart_3_category_distribution.png)

## 🚀 Technical Execution
The core processing is vector-optimized using Pandas series operations to ensure high efficiency on large data frames, avoiding slow looping functions. 

To run the pipeline:
1. Clone this repository.
2. Install dependencies: `pip install pandas matplotlib`
3. Run the notebook or script cell execution blocks.
