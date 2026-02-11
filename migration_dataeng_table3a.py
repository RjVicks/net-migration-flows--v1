import pandas as pd
import numpy as np
import sqlite3

df = pd.read_excel(
    io="Net Migration Flows -v5 - 2025.xlsx",
    sheet_name='Table 3a',
    skiprows=5
)

# ----- Data wrangling -----
df.columns = ['Flow', 'Year', 'All Nationalities', 'British', 'EU+', 'Non-EU+']
df['Year'] = df['Year'].str.replace(r'\D', '', regex=True).astype(int)
# Percentages
df['British Percentage'] = (round(df['British'] / df['All Nationalities'], 2)) * 100
df['EU+ Percentage'] = (round(df['EU+'] / df['All Nationalities'], 2)) * 100
df['Non-EU+ Percentage'] = (round(df['Non-EU+'] / df['All Nationalities'], 2)) * 100


def select_indicies(start, end, step):
    indicies_to_select = [x for x in range(start, end, step)]
    temp_df = df.iloc[indicies_to_select]
    temp_df.index = np.arange(1, len(temp_df) + 1)
    return temp_df

df1 = select_indicies(2,51,4)
df2 = select_indicies(53, 102,4)
df3 = select_indicies(104, 153,4)

# ------ Calculated Columns ------ 
# Year on Year change.
def get_year_on_year_differences(dfstar):
    df1temp1 = df1[['All Nationalities', 'British', 'EU+', 'Non-EU+']].iloc[0:12]
    df1temp1.index = np.arange(2, len(df1temp1)+2)

    df1temp2 = df1[['All Nationalities', 'British', 'EU+', 'Non-EU+']].iloc[1:13]
    df1temp2.index = np.arange(2, len(df1temp2)+2)
    df1temp3 = df1temp2 - df1temp1
    df1temp3.columns = ['All Nationalties YoY Difference', 'British YoY Difference', 'EU+ YoY Difference', 'Non-EU+ YoY Difference']
    df1temp4 = pd.DataFrame({
        'All Nationalties YoY Difference' : 0, 
        'British YoY Difference' : 0, 
        'EU+ YoY Difference' : 0, 
        'Non-EU+ YoY Difference' : 0
    },
    index=np.arange(1,2)
    )
    return pd.concat([df1temp4, df1temp3])

df1 = df1.join(get_year_on_year_differences(df1))



# Connect to SQLite database (or create it if it doesn't exist)
conn = sqlite3.connect('migration.db')

# Write the DataFrame to a table named 'people'
df1.to_sql('immigration', conn, if_exists='replace', index=False)
df2.to_sql('emigration', conn, if_exists='replace', index=False)
df3.to_sql('netmigration', conn, if_exists='replace', index=False)

# Close the connection
conn.close()
