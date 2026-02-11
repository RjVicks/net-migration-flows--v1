import streamlit as st
import sqlite3
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# emojis: https://www.webfx.com/tools/emoji-cheat-sheet/
st.set_page_config(page_title="Immigration Dashboard")
# Section 0 - Headers
st.image("UK+Visa+and+Immigration+Requirements+2025+latest+guide+and+guideliness.webp")
st.title("Immigration Dashboard")
st.markdown('''
This page contains a series of graphs and tables which describe migration patterns into and out of the UK since 2012.   
The data used on this page and the following defintions are taken from the Office for National Statistics website.  
According to the UN definition, a **Migrant** is a person who moves to a country other than that of his or her usual residence for a period of at 
least a year (12 months), so that the country of destination effectively becomes his or her new country of usual residence.   
**Immigration** is defined as a migrant coming into the UK from a source country.   
**Emigration** is defined as a migrant moving from of the UK to a destination county.  
Further definitions and guidance on the dataset can be found at the bottom of the page.
Although, one other definition is worth mentioning, that is EU+. **EU+** refers to nationals 
from all EU countries and those from Norway, Iceland, Liechtenstein and Switzerland.     
''' )

hide_st_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            </style>
            """
st.markdown(hide_st_style, unsafe_allow_html=True)