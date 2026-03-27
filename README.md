# PhonePe-Transaction-Insights
This is an end-to-end data analysis project using the PhonePe Pulse dataset, where raw JSON data is transformed into structured insights using Python and MySQL. The project includes SQL-based analysis and an interactive Streamlit dashboard to visualize transaction trends, user behavior, and business insights.

## 📌 Project Overview

This project analyzes PhonePe transaction data across India to uncover meaningful insights into digital payment trends, user behavior, and insurance adoption.

The workflow includes:
- Extracting data from raw JSON files  
- Storing it in a structured MySQL database  
- Analyzing it using SQL  
- Visualizing insights through an interactive Streamlit dashboard  

## 🎯 Business Objectives

- Identify top-performing states and districts  
- Analyze transaction types and payment patterns  
- Understand phone brand usage among users  
- Track yearly and quarterly growth trends  
- Measure insurance adoption since 2020  
- Generate actionable business insights

## 🛠️ Tech Stack

| Tool | Purpose |
|------|--------|
| Python | Data extraction & processing |
| MySQL | Database storage |
| Pandas | Data analysis |
| SQLAlchemy | Database connection |
| Plotly Express | Data visualization |
| Streamlit | Dashboard development |
| Jupyter Notebook | Data exploration |


## 🗄️ Database Structure

The project uses a MySQL database called `phonepe_db` with 9 tables:

### 🔹 Aggregated Tables (State Level)
- `aggregated_transaction` – Transaction types by state (5,034 rows)  
- `aggregated_user` – Phone brands by state (6,732 rows)  
- `aggregated_insurance` – Insurance data by state (682 rows)  

### 🔹 Map Tables (District Level)
- `map_transaction` – Transactions by district (20,604 rows)  
- `map_user` – Users by district (20,608 rows)  
- `map_insurance` – Insurance by district (13,876 rows)  

### 🔹 Top Tables (Pincode Level)
- `top_transaction` – Top pincodes by transactions (9,999 rows)  
- `top_user` – Top pincodes by users (10,000 rows)  
- `top_insurance` – Top pincodes by insurance (6,668 rows)  

**📊 Total Records: 94,203 rows**

## 📊 Dashboard Pages

- 🏠 **Home** – Key metrics overview  
- 💳 **Transactions** – State, type & pincode analysis  
- 👥 **Users** – Phone brands & user distribution  
- 🛡️ **Insurance** – Insurance insights  
- 📈 **Trends** – Growth analysis (yearly & quarterly)  
- 💡 **Insights** – Key findings & recommendations



