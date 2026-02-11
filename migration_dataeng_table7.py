import pandas as pd
import numpy as np
import sqlite3

df = pd.read_excel(
    io="Net Migration Flows -v5 - 2025.xlsx",
    sheet_name='Table 7',
    skiprows=5
)

# ----- Data wrangling -----
df.columns = ['Year', 'Sex', 'Age band', 'Immigration', 'Emigration', 'Net Migration']
df['Year'] = df['Year'].str.replace(r'\D', '', regex=True).astype(int)

print(df.to_string())

df10 = df .iloc[0:8]
df11 = df .iloc[8:16]
df12 = df .iloc[16:24]

# Connect to SQLite database (or create it if it doesn't exist)
conn = sqlite3.connect('migration.db')

# Write the DataFrame to a table named 'people'
df10.to_sql('immigration_sex_all', conn, if_exists='replace', index=False)
df11.to_sql('immigration_sex_male', conn, if_exists='replace', index=False)
df12.to_sql('immigration_sex_female', conn, if_exists='replace', index=False)

# Close the connection
conn.close()
