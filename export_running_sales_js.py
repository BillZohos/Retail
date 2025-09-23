import sqlite3
import pandas as pd

# Connect to the SQLite database
conn = sqlite3.connect('online_retail.db')

# SQL query for running total sales per day
query = '''
SELECT
  SaleDate,
  TotalSales,
  SUM(TotalSales) OVER (ORDER BY SaleDate) AS RunningTotalSales
FROM (
  SELECT DATE(InvoiceDate) AS SaleDate, SUM(Quantity * UnitPrice) AS TotalSales
  FROM online_retail
  GROUP BY DATE(InvoiceDate)
  ORDER BY SaleDate
) daily_sales;
'''

# Read the data into a pandas DataFrame
df = pd.read_sql_query(query, conn)

# Close the connection
conn.close()

# Write the data to data.js in the required format
with open('webapp/data.js', 'w') as f:
    f.write('// Auto-generated from SQLite database\n')
    f.write('const runningSalesData = [\n')
    for i, row in df.iterrows():
        f.write(f"  {{ date: '{row['SaleDate']}', runningTotal: {row['RunningTotalSales']} }},\n")
    f.write('];\n')
