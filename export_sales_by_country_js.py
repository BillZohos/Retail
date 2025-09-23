import sqlite3
import pandas as pd

conn = sqlite3.connect('online_retail.db')
query = '''
SELECT Country, SUM(Quantity * UnitPrice) AS TotalSales
FROM online_retail
GROUP BY Country
ORDER BY TotalSales DESC;
'''
df = pd.read_sql_query(query, conn)
conn.close()

with open('webapp/data_map.js', 'w') as f:
    f.write('// Auto-generated from SQLite database\n')
    f.write('const salesByCountry = {\n')
    for i, row in df.iterrows():
        country = row['Country'].replace("'", "\'")
        f.write(f"  '{country}': {row['TotalSales']},\n")
    f.write('};\n')
