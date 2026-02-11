import streamlit as st
import sqlite3
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Connect to the SQLite database
conn = sqlite3.connect('migration.db')
df3 = pd.read_sql_query("SELECT * FROM netmigration", conn)

st.header("Net Migration (Immigration minus Emigration)")
st.markdown('''
The Net Migration trends are interesing. Non-EU+ countries follow a similar pattern to immigration, with a sharp rise in migrants coming to the UK from Non-EU+ countries
from 2020 onwards.  
More interesting are the trends amongst the EU+ and British groups. Net migration for EU+ is increasing from 2012 onward right up to 2015 and then decreases from 2016 onwards,
until falling below zero in 2021 with 71,000 EU+ migrants leaving the country on net. Net migration continues to trend around this mark up to 2024, which recored the highest number
of EU+ migrants leaving the UK (on net) in a given year in the past 13 years (2012 - 2024). With the number maximally peaking in 2015 at 287,000 and minimially troughing 
in 2024 at negative 96,000. A decrease of 383,000 in a 9 year period. It will be interesting to see if this number continues to decrease, continues trending the same
or increases.  
British net migration trends are very different in nature to that of the EU+ category. The data shows a near horizontal line (by statistical standards) for British net
migration from 2012 to 2020, trending around minus 80,0000 mark. That is on net 80,000 British people were emigrating from the UK per year during this time period.
There is then an increase to 32,000 in the year 2021. The only positive figure for British net migration across the thirteen year period captured by the dataset.
Net migration then appears to bobble around a little below zero with some variance for the next 3 three years. Although these values are far shot from the pre 2020
levels. Covid and a heightening geo-political and economic climate can be speculated as causes for such trends.
''')
tab1, tab2= st.tabs(["Bar Chart", "Line Chart"])
with tab1:
    fig2 = px.bar(df3, x='Year', y=['All Nationalities'], labels={'value':'Net Number of Migrants'}, title="Net Migration Bar Chart")
    st.plotly_chart(fig2)
with tab2:
    fig7 = px.line(df3, x='Year', y=['British', 'EU+', 'Non-EU+'], labels={'value':'Number of Emigrants'}, title="Net Migration Line Chart")
    st.plotly_chart(fig7)

def style_header():
    return [
        dict(selector="th", props=[("background-color", "#F1F1F1"), ("color", "black"), ("font-size", "16px")])
    ]
styled_df3 = df3.style.set_table_styles(style_header())
st.table(styled_df3)

hide_st_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            </style>
            """
st.markdown(hide_st_style, unsafe_allow_html=True)