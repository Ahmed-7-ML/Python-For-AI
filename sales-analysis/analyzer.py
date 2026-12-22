"""
Files:
    - CSV files - Spreadsheet data from Excel or databases
    - JSON files - API responses and configuration data
    - XML files - Structured data from various systems
    - Text files - Raw text for processing
    - Parquet files - Efficient data storage format

    CSV files:
        pandas - Best for data analysis (recommended)
        csv module - Built-in, for simple operations
    JSON files:
        json module - Built-in, handles all JSON operations
        pandas - Can read/write JSON with DataFrames
    Other formats:
        xml.etree - Built-in XML parsing
        openpyxl - Excel files (.xlsx)
        PyPDF2 - PDF files
"""

import pandas as pd
import json
import os
from helpers import calculate_total, format_currency

# Read the csv file
df = pd.read_csv('../sales-analysis/data/sales.csv')
print(f"CSV Data:\n{df}")
print(f"\nShape: {df.shape[0]} rows, {df.shape[1]} columns")

# Quick operation: calculate total for each row
# df['total'] = df['quantity'] * df['price']
totals = []
for index, row in df.iterrows():
    total = calculate_total(row['quantity'], row['price'])
    totals.append(total)

df['total'] = totals
print("\nWith totals:")
print(df)

# Display with formatted totals
print("Sales Data:")
for index, row in df.iterrows():
    formatted_total = format_currency(row['total'])
    print(f"{row['product']}: {formatted_total}")

# Show grand total
grand_total = df['total'].sum()
formatted_grand_total = format_currency(grand_total)
print(f"\nGrand Total: {formatted_grand_total}")

# Create output directory
os.makedirs('output', exist_ok=True)

# Save as different formats

# 1. JSON format (good for web APIs)
df.to_json('output/sales_data.json', orient='records', indent=2)

# 2. Excel format (good for sharing)
df.to_excel('output/sales_data.xlsx', index=False)

# 3. Updated CSV (with our new total column)
df.to_csv('output/sales_data.csv', index=False)

print("\nFiles saved:")
print("- output/sales_data.json")
print("- output/sales_data.xlsx")
print("- output/sales_with_totals.csv")

# Loading different file types

# CSV
df = pd.read_csv('../sales-analysis/output/sales_data.csv')

# JSON
df = pd.read_json('../sales-analysis/output/sales_data.json')

# OR with open('..', 'r')
with open('../sales-analysis/output/sales_data.json', 'r') as f:
    data = json.load(f)
print(data)

# Excel
df = pd.read_excel('../sales-analysis/output/sales_data.xlsx')

# Text
with open('../sales-analysis/data/file.txt') as f:
    text = f.read()
print(text)
