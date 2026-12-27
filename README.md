# 📊 Sales Analytics using Python

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas)
![NumPy](https://img.shields.io/badge/NumPy-Numerical%20Computing-013243?logo=numpy)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-orange)
![Git](https://img.shields.io/badge/Git-Version%20Control-red?logo=git)
![License](https://img.shields.io/badge/License-MIT-green)

> 🚀 An end-to-end **Sales Analytics** project demonstrating industry-standard **Data Cleaning, Exploratory Data Analysis (EDA), Business KPI Analysis, Data Visualization, and Automated Executive Business Report Generation** using Python.

---

# 📌 Table of Contents

* Project Overview
* Business Problem
* Objectives
* Tech Stack
* Project Structure
* Dataset Information
* Data Cleaning
* Exploratory Data Analysis
* Business KPIs
* Visualizations
* Business Report
* Business Insights
* Business Recommendations
* Project Screenshots
* Installation
* How to Run
* Project Workflow
* Skills Demonstrated
* Resume Project Summary
* Future Improvements
* Learning Outcomes
* Author

---

# 📖 Project Overview

Organizations generate thousands of sales transactions every day. Raw transactional data alone provides little business value unless it is cleaned, analyzed, and transformed into actionable insights.

This project demonstrates the complete lifecycle of a real-world Data Analytics project using Python. Starting from raw sales data, the project performs data cleaning, exploratory analysis, KPI calculation, visualization, and automated executive report generation.

The goal is to help business stakeholders make data-driven decisions regarding revenue growth, customer retention, inventory planning, and product performance.

---

# 💼 Business Problem

Business managers often face questions such as:

* Which product category generates the highest revenue?
* Who are the most valuable customers?
* Which months perform better or worse?
* Which products should receive higher inventory?
* How is the business growing over time?

This project answers these questions through automated analysis and reporting.

---

# 🎯 Project Objectives

* Clean raw sales data
* Handle missing values and duplicates
* Perform exploratory data analysis
* Generate business KPIs
* Analyze customer purchasing behavior
* Analyze product category performance
* Identify top-performing products
* Track monthly revenue growth
* Generate professional visualizations
* Automatically create executive business reports

---

# 🛠️ Tech Stack

| Technology   | Purpose                    |
| ------------ | -------------------------- |
| Python       | Programming Language       |
| Pandas       | Data Cleaning & Analysis   |
| NumPy        | Numerical Computing        |
| Matplotlib   | Data Visualization         |
| Tabulate     | Professional Tables        |
| Markdown     | Business Report Generation |
| OpenPyXL     | Excel Support              |
| Git & GitHub | Version Control            |

---

# 📁 Project Structure

```text
01-sales-analysis/
├── data/      raw_sales.csv, Clean_sales.csv
├── src/       01 to 06, run in order
├── visuals/   charts and dashboards
├── reports/   Executive_Business_Report.md, data_quality_report.md
├── requirements.txt
├── LICENSE
└── README.md
```

---

# 📂 Dataset Information

The dataset contains transactional sales records.

### Columns

| Column       | Description             |
| ------------ | ----------------------- |
| OrderID      | Unique Order Identifier |
| OrderDate    | Date of Purchase        |
| CustomerID   | Customer Identifier     |
| ProductName  | Product Name            |
| Category     | Product Category        |
| Quantity     | Quantity Purchased      |
| Unit Price   | Price Per Unit          |
| Discount (%) | Discount Applied        |
| Final Amount | Final Sales Amount      |

---

# 🧹 Data Cleaning

The project performs:

* Removed duplicate records
* Removed null values
* Corrected data types
* Converted dates into DateTime format
* Standardized column names
* Removed invalid transactions
* Exported cleaned dataset

---

# 📊 Exploratory Data Analysis (EDA)

The analysis includes:

* Revenue Analysis
* Customer Analysis
* Product Analysis
* Category Analysis
* Monthly Revenue Trend
* Quantity Analysis
* Discount Analysis

---

# 📈 Business KPIs

The project automatically calculates:

* Total Revenue
* Average Order Value
* Total Orders
* Unique Customers
* Total Categories
* Highest Selling Category
* Top Customer
* Monthly Revenue
* Month-over-Month Growth
* Revenue Distribution

---

# 📉 Visualizations

The project generates:

* Revenue by Category (Bar Chart)
* Monthly Revenue Trend (Line Chart)
* Revenue Share by Category (Pie Chart)
* Top Customers
* Quantity Sold by Category
* Revenue Distribution (Histogram)
* Monthly Orders
* Correlation Heatmap (Optional)

---

# 📄 Automated Business Report

The project automatically generates an Executive Business Report containing:

* Executive Summary
* KPI Dashboard
* Monthly Performance
* Revenue Analysis
* Customer Analysis
* Product Analysis
* Business Insights
* Strategic Recommendations
* Final Conclusion

Output Formats:

* Markdown (.md)

---

# 💡 Business Insights

The project provides answers to business questions such as:

* Which category generates the highest revenue?
* Which customers contribute the highest sales?
* Which products perform best?
* Which months experience lower growth?
* Which business areas require improvement?

---

# 🚀 Business Recommendations

Based on the analysis, the report recommends:

* Increase inventory for top-selling categories
* Reward high-value customers through loyalty programs
* Improve marketing during slow months
* Focus promotions on best-selling products
* Monitor KPIs regularly for continuous improvement

---

# 📊 Executive & Detailed Dashboards

The reporting module uses a cool-blue financial-reporting theme with white panels and a consistent executive overview and detailed sales dashboard from `Clean_sales.csv`. The dashboard scope is January–March 2026 for the 50-order practice dataset.

| KPI | Value |
| :--- | ---: |
| Recorded revenue | INR 591,156.20 |
| Total orders | 50 |
| Average order value (45 priced orders) | INR 13,136.80 |
| Customers | 10 |
| Total quantity | 128 units |
| Revenue amount coverage | 90% |

### Executive overview

![Executive sales performance dashboard](01-sales-analysis/visuals/DashBoard.png)

### Detailed sales analysis

![Sales composition and order behavior dashboard](01-sales-analysis/visuals/DashBoard_Charts.png)

> Five orders have no recorded amount. Monetary metrics exclude these orders; order, customer, payment and quantity metrics use all orders. The figures describe the practice dataset, not actual client results.

### Regenerate the dashboards

From the `01-sales-analysis` directory:

```bash
python src/dashboard.py
python -m unittest discover -s tests -v
```

The existing analysis and visualization scripts also call the shared dashboard generator. Outputs remain in `visuals/`, preserving existing screenshot links.

---

# ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/Akash82945/Data-Analysis-Projects.git
```

Move into the project folder:

```bash
cd Data-Analysis-Projects/01-sales-analysis
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# ▶️ How to Run

```bash
python src/01_dataset_understanding.py
python src/02_data_cleaning.py
python src/03_data_analysis.py
python src/04_Data_Visualization.py
python src/05_Business_Report.py
python src/06_Data_Quality_Report.py
```

---

# 🔄 Project Workflow

```text
Raw Sales Data
        │
        ▼
Data Cleaning
        │
        ▼
Exploratory Data Analysis
        │
        ▼
Business KPI Generation
        │
        ▼
Data Visualization
        │
        ▼
Business Insights
        │
        ▼
Executive Report Generation
```

---

# 💻 Skills Demonstrated

* Python Programming
* Pandas
* NumPy
* Data Cleaning
* Exploratory Data Analysis
* Business Analytics
* Data Visualization
* Automated Reporting
* Git & GitHub
* Problem Solving

---

# 💼 Resume Project Summary

Developed an end-to-end Sales Analytics project using Python to clean transactional sales data, perform exploratory data analysis, calculate business KPIs, generate insightful visualizations, and automate executive business reporting. The project demonstrates practical experience in data preprocessing, business intelligence, reporting automation, and decision support.

---

# 🔮 Future Improvements

* Interactive Streamlit Dashboard
* Power BI Dashboard
* SQL Integration
* Sales Forecasting
* Customer Segmentation (RFM Analysis)
* Profit Margin Analysis
* Regional Sales Dashboard
* Automated Email Reporting

---

# 📚 Learning Outcomes

During this project, I learned:

* Real-world data cleaning techniques
* Exploratory Data Analysis (EDA)
* KPI calculation
* Business reporting
* Data visualization
* Project organization
* Git & GitHub workflow
* Business-oriented problem solving

---

# 👨‍💻 Author

**Akash Kumar**

B.Tech (Artificial Intelligence & Machine Learning)

Aspiring Data Analyst

### Skills

* Python
* SQL
* Excel
* Power BI
* Pandas
* NumPy
* Matplotlib
* Git & GitHub

### Connect

* GitHub: https://github.com/Akash82945
* LinkedIn: https://linkedin.com/in/akash82945

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

Feedback and suggestions are always welcome!
