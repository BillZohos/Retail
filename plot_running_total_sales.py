import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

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

# Plot the running total sales as a line graph
plt.figure(figsize=(12, 6))
plt.plot(df['SaleDate'], df['RunningTotalSales'], label='Running Total Sales')
plt.xlabel('Date')
plt.ylabel('Running Total Sales')
plt.title('Running Total Sales Over Time')
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.show()
