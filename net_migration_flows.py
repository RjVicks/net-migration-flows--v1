import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# emojis: https://www.webfx.com/tools/emoji-cheat-sheet/
st.set_page_config(page_title="Immigration Dashboard")

df = pd.read_excel(
    io="Net Migration Flows -v5 - 2025.xlsx",
    sheet_name='Table 1',
    skiprows=5
    
)

# ----- Data wrangling -----
df.columns = ['Flow', 'Year', 'All Nationalities', 'British', 'EU+', 'Non-EU+']
df['Year'] = df['Year'].str.replace(r'\D', '', regex=True).astype(int)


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

# Percentages
df1['British Percentage'] = (df1['British'] / df1['All Nationalities']) * 100
df1['EU+ Percentage'] = (df1['EU+'] / df1['All Nationalities']) * 100
df1['Non-EU+ Percentage'] = (df1['Non-EU+'] / df1['All Nationalities']) * 100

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

st.markdown("""---""")

# ---------- Section 1 - Immigration ----------
st.header("Immigration")


# 1.1 ----- Non-EU+ Immirgration -----

def plot_bar_chart(y1, label):
    fig4 = px.bar(df1, x='Year', y=y1, labels=label, title=y1 + " Number of Immigrants")
    st.plotly_chart(fig4)

# 1.1.1 Non-EU+ Immigration Graphs
st.markdown('''
**Please click on the legends keys to select or deselect the line from the graph.**
The column chart should give you an overall feel for immigration to the UK.  
We'll break the figures up further in subsequent graphs to draw out key points and analyses. Ponder on the graph below and see what conclusion you can draw.  
''' )
tab1, tab2, tab3 = st.tabs(["Stacked Bar Chart", "Line Chart", "100% Stacked Bar"])
with tab1:
    fig4 = px.bar(df1, x='Year', y=['British', 'EU+', 'Non-EU+'], labels={'value':'Number of Immigrants'}, title="Total Number of Immigrants")
    st.plotly_chart(fig4)
with tab2:
    fig1 = px.line(df1, x='Year', y=['British', 'EU+', 'Non-EU+'], labels={'value':'Number of Immigrants'}, title="Total Number of Immigrants")
    st.plotly_chart(fig1)
with tab3:
    fig5 = go.Figure()
    fig5.add_trace(go.Bar(
        y=df1["British Percentage"],
        x=df1["Year"],
        name="British Percentage"
    ))
    fig5.add_trace(go.Bar(
        y=df1["EU+ Percentage"],
        x=df1["Year"],
        name="EU+ Percentage"
    ))
    fig5.add_trace(go.Bar(
        y=df1["Non-EU+ Percentage"],
        x=df1["Year"],
        name="Non-EU+ Percentage"
    ))
    fig5.update_layout(
            yaxis=dict(
            title_text="Immigration %",
            tickmode="array"
        ),
        autosize=False,
        width=1000,
        height=400,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        title={
            'text': "Immigration Percent",
            'y':0.96,
            'x':0.5,
            'xanchor': 'center',
            'yanchor': 'top'},
        barmode='stack')
    st.plotly_chart(fig5)

st.subheader("Non-EU+ Immigration")
st.markdown("""
**Highlights**: notice the sharp increase in immigrants from non EU+ countries from 2020 onwards. This trend can be explained by the Ukrainian Regugee Scheme
and the Hong Kong British Nationals Oversees scheme. Please [further down] for more information on the 'reasons for immigration'.  
This trend lasts until 2022 when the rate of increase tappers off in 2023 and then decreases in 2024.
""")
plot_bar_chart(y1='Non-EU+', label={'value':'Number of Immigrants'})

# 1.1.2 Waterfall Chart ------------
# 1.1.2.1 Waterfall Chart Text ------------
st.markdown('''
#### Waterfall Chart
Consider the waterfall chart below, which looks at Non-EU+ immigration to the UK.
In case you are unfamiliar, a waterfall chart,  consists of columns which are either totals (in blue) or changes (positive in green and negative in red).  
For example, in 2012 the number of immigrants from Non-EU+ countries was 230,000. In 2013 this number was 234,000. Hence the green intermediate column of 4,000 between the 2012 and 2013 values.
The waterfall chart draws out the sharp year-on-year changes in the number of migrants coming to the UK from 'Non-EU+' countries from 2020 onwards.
The waterfall chart allows the observer to consider these changes while keeping an eye on the actual number of migrants coming from EU+ countries.  
''' )
# 1.1.2.2 Waterfall Chart Computation and Plotting ------------

# create waterfall x and y lists - a variation on insertion sort
def create_lists_for_waterfall(zstring1, zsrting2):
    z1 = df1[zstring1].to_list()
    z2 = df1[zsrting2].to_list()
    y1 = []
    y1.append(z1[0])
    for i in range(1,len(z1)):
        y1.append(z2[i])
        y1.append(0)
    z3 = df1['Year'].to_list()
    x1 = []
    for i in range(0, len(z3)):
        x1.append(str(z3[i]) + " T.")
        x1.append(str(z3[i]) + " C.")
    del x1[25]
    return x1, y1

x1, y1 = create_lists_for_waterfall('Non-EU+', 'Non-EU+ YoY Difference')



fig_waterfall1 = go.Figure(go.Waterfall(
    name = "Non-EU+ Migration", orientation = "v",
    measure = ["absolute", "relative", "total", "relative", "total", "relative",
               "total", "relative", "total", "relative", "total", "relative",
              "total", "relative", "total", "relative", "total", "relative",
              "total", "relative", "total", "relative", "total", "relative",
              "total"],
    x = x1,
    y = y1,
))
fig_waterfall1.update_layout(
        title = "Non-EU+ Immigration",
        showlegend = False
)

fig_waterfall1.update_xaxes(
    tickvals=x1,
    ticktext=[str(int(x/2 + 12)) if x % 2 == 0 else "" for x in range(len(x1))]
)
st.plotly_chart(fig_waterfall1)

# ----- 1.2 EU+ Immirgation -----
st.subheader("EU+ Immigration")
st.markdown("""
**Highlights**:
Notice the steady year-on-year decrease in immigrants from EU+ countries since 2016. The force behind this change is likely to be Brexit.
""")
# 1.2.1 EU+ Immirgation Bar Chart
plot_bar_chart(y1='EU+', label={'value':'Number of Immigrants'})

# 1.2.2 EU+ Immirgation Waterfall Chart
st.markdown("""
#### Waterfall chart
Consider again the waterfall chart below to highlight the year-on-year changes.
""")
x2, y2 = create_lists_for_waterfall('EU+', 'EU+ YoY Difference')
fig_waterfall2 = go.Figure(go.Waterfall(
    name = "Non-EU+ Migration", orientation = "v",
    measure = ["absolute", "relative", "total", "relative", "total", "relative",
               "total", "relative", "total", "relative", "total", "relative",
              "total", "relative", "total", "relative", "total", "relative",
              "total", "relative", "total", "relative", "total", "relative",
              "total"],
    x = x2,
    y = y2,
))
fig_waterfall2.update_layout(
        title = "EU+ Immigration",
        showlegend = False
)
fig_waterfall2.update_xaxes(
    tickvals=x2,
    ticktext=[str(int(x/2 + 12)) if x % 2 == 0 else "" for x in range(len(x2))]
)
st.plotly_chart(fig_waterfall2)

# 1.3 ----- British Immigration -----
x3, y3 = create_lists_for_waterfall('British', 'British YoY Difference')
st.subheader("British Immigration")
st.markdown('''
There are six different types of British nationality: 

British citizenship 
British Overseas Territories citizen 
British overseas citizen 
British subject 
British National (Overseas) 
British protected person 

For the purposes of our estimates, we have treated British National (Overseas) as a separate category within the non-EU+ country grouping. All other types of British nationality are included in our British nationals estimates. 

For more information, see the Types of British nationality guide on GOV.UK. 
Please also see definition 8.

Someone who was a British Overseas Territories citizen by connection with Hong Kong lost that citizenship on 30 June 1997, when sovereignty returned to China. However, such a person was able to register as a British National (Overseas) (BN(O)) before 1 July 1997. For more information, see the Types of British nationality guide on GOV.UK.

On 31 January 2021, the UK launched a bespoke immigration route for BN(O) status holders and their families from Hong Kong.
''')
plot_bar_chart(y1='British', label={'value':'Number of Immigrants'})
fig_waterfall3 = go.Figure(go.Waterfall(
    name = "Non-EU+ Migration", orientation = "v",
    measure = ["absolute", "relative", "total", "relative", "total", "relative",
               "total", "relative", "total", "relative", "total", "relative",
              "total", "relative", "total", "relative", "total", "relative",
              "total", "relative", "total", "relative", "total", "relative",
              "total"],
    x = x3,
    y = y3,
))
fig_waterfall3.update_layout(
        title = "British Immigration",
        showlegend = False
)
fig_waterfall3.update_xaxes(
    tickvals=x3,
    ticktext=[str(int(x/2 + 12)) if x % 2 == 0 else "" for x in range(len(x3))]
)
st.plotly_chart(fig_waterfall3)



# 1.4 ------ Immigration Table ------
st.markdown("**Immigration Table**")
def style_header():
    return [
        dict(selector="th", props=[("background-color", "#a9a9a9"), ("color", "black"), ("font-size", "16px")])
    ]
styled_df1 = df1.style.set_table_styles(style_header())
st.table(styled_df1)

st.markdown("""---""")

# Section 2 - Emirgration
st.header("Emigration")
st.markdown('''
As mentioned above emigration concerns migrants moving out of the UK to another country for more than one year.  
The trends here are intersting although hard to describe without more data, one can only speculate.  
Notice the increase in emigration up to around 2021 from EU+ countries, which then decreases from 268,000 in 2021 to 217000 2022, and then further
to 188,000 in 2023. Such changes could possibly be explained by less EU+ immigrants coming into the country from 2016 onwards, including those on short stay visas.  

''')


fig2 = px.line(df2, x='Year', y=['British', 'EU+', 'Non-EU+'])
st.plotly_chart(fig2)
styled_df2 = df2.style.set_table_styles(style_header())
st.table(styled_df2)

st.markdown("""---""")

# Section 3 - Net Migrarion
st.header("Net Migration (Immigration minus Emigration)")
st.markdown('''
The Net Migration trends are interesing. Non-EU+ countries follow a similar pattern to immigration, with a sharp rise in migrants coming to the UK from Non-EU+ countries
from 2020 onwards.  
More interesting are the trends amongst the EU+ and British groups. Net migration for EU+ is increasing from 2012 onward right up to 2015 and then decreases from 2016 onwards,
until falling below zero in 2021 with 71,000 EU+ migrants leaving the country. Net migration continues to trend around this mark up to 2024, which recored the highest number
of EU+ migrants leaving the UK in a given year in the past 13 years (2012 - 2024). With the number maximally peaking in 2015 at 287,000 and minimially troughing 
in 2024 at minus 96,000. A decrease of 383,000 in a 9 year period. It will be interesting to see if this number continues to decrease, continues trending the same
or increases. Possibly reasons for an increase could be if the number of EU+ persons living in the UK decreases so less leave per year.  
British net migration trends are very different in nature to that of the EU+ category. The data shows a near horizontal line (by statistical standards) for British net
migration from 2012 to 2020, trending around minus 80,0000 mark. That is on net 80,000 British people were emigrating from the UK per year during this time period.
There is then an increase to 32,000 in the year 2021. The only positive figure for British net migration across the thirteen year period captured by the dataset.
Net migration then appears to bobble around a little below zero with some variance for the next 3 three years. Although these values are far shot from the pre 2020
levels. Covid and a heightening geo-political and economic climate can be speculated as causes for such trends.
''')
fig3 = px.line(df3, x='Year', y=['British', 'EU+', 'Non-EU+'])
st.plotly_chart(fig3)
styled_df3 = df3.style.set_table_styles(style_header())
st.table(styled_df3)


# ---- HIDE STREAMLIT STYLE ----
hide_st_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            </style>
            """
st.markdown(hide_st_style, unsafe_allow_html=True)