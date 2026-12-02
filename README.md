# E-Commerce Transactions – Exploratory Data Analysis

## Project Overview
This project analyzes approximately 2 million e-commerce transaction records to identify patterns in customer behavior, product returns, delivery performance, payment preferences and regional revenue.

## Objectives
- Analyze product returns and return reasons.
- Study delivery performance across states and categories.
- Understand payment mode preferences.
- Compare revenue across regions and product categories.
- Analyze customer segmentation and repeat purchases.
- Identify trends and data anomalies.
- Provide actionable business recommendations.

## Dataset
- Records: 2,000,000
- Columns: 30
- Domain: Indian E-Commerce Transactions

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Google Colab
- ReportLab

## Project Structure
- `data/` – Cleaned dataset
- `notebooks/` – EDA notebook
- `scripts/` – Data cleaning Python script
- `reports/` – Cleaning report, EDA report and executive summary

## Data Cleaning
- Removed exact duplicate records.
- Converted date columns to datetime.
- Standardized boolean fields.
- Checked missing values and categorical consistency.
- Investigated logical inconsistencies, invalid discounts, prices and outliers.
- Preserved uncertain values rather than applying unsupported corrections.

## Analysis Performed
1. Return Analysis
2. Delivery Analysis
3. Payment Mode Analysis
4. Regional Analysis
5. Product Category Analysis
6. Customer Segmentation and LTV
7. Time Series Analysis
8. Outlier and Anomaly Analysis

## Key Findings
- Electronics had the highest category return rate at approximately 15.15%.
- Tamil Nadu had the highest state return rate at approximately 15.25%.
- Approximately 80% of returns occurred within 25 days.
- Average delivery time was approximately 9 days across categories.
- COD represented approximately 16.71% of dataset records.

## Limitations
- Promised delivery dates were unavailable to confirm actual on-time delivery.
- COGS was unavailable to calculate actual profit margins.
- Monetary impact of payment-mode changes requires additional cost assumptions.

## Reports
See the `reports/` folder for the detailed cleaning report, EDA report and executive summary.

## Conclusion
The project uses exploratory data analysis to understand e-commerce business performance and identify opportunities to improve customer experience and operational efficiency.
