import pandas as pd
import numpy as np
import sqlite3

df = pd.read_excel(
    io="Net Migration Flows -v5 - 2025.xlsx",
    sheet_name='Table 4',
    skiprows=5
)

# ----- Data wrangling -----
df.columns = ['Flow', 'Year', 'All reasons', 'Work (Main applicant)', 'Work (Dependent)', 'Study (Main applicant)', 'Study (Dependent)', 
              'Family (Def. 7)', 'Humanitarian (BNO Def. 8)', 'Humanitarian Resettlement (Def. 9)', 'Humanitarian (Ukraine Def. 9)', 'Asylum (Def. 11)',
              'Other (Def. 12)']
df['Year'] = df['Year'].str.replace(r'\D', '', regex=True).astype(int)

reasons = ['Work (Main applicant)', 'Work (Dependent)', 'Study (Main applicant)', 'Study (Dependent)', 
              'Family (Def. 7)', 'Humanitarian (BNO Def. 8)', 'Humanitarian Resettlement (Def. 9)', 'Humanitarian (Ukraine Def. 9)', 'Asylum (Def. 11)',
              'Other (Def. 12)']

for reason in reasons:
    column_str = reason + ' Percentage'
    df[column_str] = (round(df[reason] / df['All reasons'], 2)) * 100



def select_indicies(start, end, step):
    indicies_to_select = [x for x in range(start, end, step)]
    temp_df = df.iloc[indicies_to_select]
    temp_df.index = np.arange(1, len(temp_df) + 1)
    return temp_df

df1 = select_indicies(2,23,4)
df2 = select_indicies(25, 46,4)
df3 = select_indicies(48, 69,4)





# Connect to SQLite database (or create it if it doesn't exist)
conn = sqlite3.connect('migration.db')

# Write the DataFrame to a table named 'people'
df1.to_sql('immigration_reasons', conn, if_exists='replace', index=False)
df2.to_sql('emigration_reasons', conn, if_exists='replace', index=False)
df3.to_sql('netmigration_reasons', conn, if_exists='replace', index=False)

# Close the connection
conn.close()
