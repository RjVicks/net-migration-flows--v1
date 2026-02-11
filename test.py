import streamlit as st
import sqlite3
import numpy as np
import pandas as pd

conn = sqlite3.connect('migration.db')


df1 = pd.read_sql_query("SELECT * FROM immigration_reasons", conn)
print(df1.to_string())
"""df2 = pd.read_sql_query("SELECT * FROM emigration_reasons", conn)
print(df2.to_string())
df3 = pd.read_sql_query("SELECT * FROM netmigration_reasons", conn)
print(df3.to_string())"""


# Connect to your SQLite database (or create one if it doesn't exist)
cursor = conn.cursor()


df4 = pd.read_sql_query("SELECT name FROM sqlite_master WHERE type='table'", conn)
print(df4.to_string())

# Close the connection
conn.close()
