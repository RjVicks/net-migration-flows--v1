import streamlit as st
import sqlite3
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Connect to the SQLite database
conn = sqlite3.connect('migration.db')
df2 = pd.read_sql_query("SELECT * FROM emigration", conn)

st.header("Emigration")
st.markdown('''
As mentioned above emigration concerns migrants moving out of the UK to another country for more than one year.  
Notice the increase in emigration up to around 2021 from EU+ countries, which then decreases from 268,000 in 2021 to 217000 in 2022, and then further
to 188,000 in 2023. Such changes could possibly be explained by less EU+ immigrants coming into the country from 2016 onwards, including those on short stay visas.  

''')
tab1, tab2, tab3 = st.tabs(["Stacked Bar Chart", "Line Chart", "100% Stacked Bar"])
with tab1:
    fig2 = px.bar(df2, x='Year', y=['British', 'EU+', 'Non-EU+'], labels={'value':'Number of Emigrants'}, title="Total Number of Emigrants")
    st.plotly_chart(fig2)
with tab2:
    fig7 = px.line(df2, x='Year', y=['British', 'EU+', 'Non-EU+'], labels={'value':'Number of Emigrants'}, title="Total Number of Emigrants")
    st.plotly_chart(fig7)
with tab3:
    fig8 = go.Figure()
    fig8.add_trace(go.Bar(
        y=df2["British Percentage"],
        x=df2["Year"],
        name="British Percentage"
    ))
    fig8.add_trace(go.Bar(
        y=df2["EU+ Percentage"],
        x=df2["Year"],
        name="EU+ Percentage"
    ))
    fig8.add_trace(go.Bar(
        y=df2["Non-EU+ Percentage"],
        x=df2["Year"],
        name="Non-EU+ Percentage"
    ))
    fig8.update_layout(
            yaxis=dict(
            title_text="Emigration %",
            tickmode="array"
        ),
        autosize=False,
        width=1000,
        height=400,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        title={
            'text': "Emigrant Percent",
            'y':0.96,
            'x':0.5,
            'xanchor': 'center',
            'yanchor': 'top'},
        barmode='stack')
    st.plotly_chart(fig8)

def style_header():
    return [
        dict(selector="th", props=[("background-color", "#F1F1F1"), ("color", "black"), ("font-size", "16px")])
    ]
styled_df2 = df2.style.set_table_styles(style_header())
st.table(styled_df2)

st.markdown("""---""")

hide_st_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            </style>
            """
st.markdown(hide_st_style, unsafe_allow_html=True)