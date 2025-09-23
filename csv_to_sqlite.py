import pandas as pd
import sqlite3

# Load the CSV file into a pandas DataFrame
csv_file = 'Online_Retail.csv'
df = pd.read_csv(csv_file)

# Connect to SQLite database (creates file if it doesn't exist)
db_file = 'online_retail.db'
conn = sqlite3.connect(db_file)

# Write the DataFrame to a SQLite table named 'online_retail'
df.to_sql('online_retail', conn, if_exists='replace', index=False)

print(f"CSV data imported into SQLite database '{db_file}' as table 'online_retail'.")

# Close the connection
conn.close()
