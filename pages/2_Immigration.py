import streamlit as st
import sqlite3
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(layout="wide")
conn = sqlite3.connect('migration.db')
df1 = pd.read_sql_query("SELECT * FROM immigration", conn)

# ---------- Section 1 - Immigration ----------


melted_df1 = pd.melt(
    df1, 
    id_vars=['Year'],        # columns to keep (identifiers)
    value_vars=['British', 'EU+', 'Non-EU+'],     # columns to unpivot (melt into rows)
    var_name='Nationality',       # name for the melted column names
    value_name="Immigrants",  # name for the melted values
    col_level=None,
    ignore_index=True
)

sorted_melted_df1 = melted_df1.sort_values(by=['Year', 'Immigrants'])

# 1.1 ----- Non-EU+ Immirgration -----

# create waterfall x and y lists - a variation on insertion sort
def create_lists_for_waterfall(col_name1, col_name2):
    non_eu = df1[col_name1].to_list()
    non_eu_yoy_diff = df1[col_name2].to_list()

        
    y1 = []
    y1.append(non_eu[0])

    text1 = []
    text1.append(non_eu[0])
    for i in range(1,len(non_eu)):
        y1.append(non_eu_yoy_diff[i])
        y1.append(0)
        text1.append(non_eu_yoy_diff[i])
        text1.append(non_eu[i])

    year_list = df1['Year'].to_list()
    x1 = []
    for i in range(0, len(year_list)):
        x1.append(str(year_list[i]) + " T.")
        x1.append(str(year_list[i]) + " C.")
    del x1[25]
    return x1, y1, text1
    
def suffix_k_and_M(text_list, asint=False):
    text_list2 = []
    if asint:
        for x in text_list:
            if abs(x) >= 1000000:
                text_list2.append(str(int(round(x/1000000, 0))) + "M")
            elif abs(x) >= 1000:
                text_list2.append(str(int(round(x/1000,0)) )+ "k")
            else:
                text_list2.append(str(x))
    else:
        for x in text_list:
            if abs(x) >= 1000000:
                text_list2.append(str(round(x/1000000, 2)) + "M")
            elif abs(x) >= 1000:
                text_list2.append(str(round(x/1000,2)) + "k")
            else:
                text_list2.append(str(x))

    return text_list2


    
st.header("Immigration - The Big Picture")
# 1.1.1 Non-EU+ Immigration Graphs
st.markdown('''
The column chart below should give you an overall feel for immigration to the UK.
We'll break the figures up further in subsequent graphs to draw out key points. Ponder on the graph below and see what conclusion you can draw.  
**Please click on the tabs below to see this data displayed in multiple different ways. What’s your favourite?**  
**Please click on the legends keys to select or deselect the line from the graph.**''')


# High Level Tabs - NonEU+, EU+, British
 
tab0_column_chart, tab4_ccc, tab1_scc, tab2_lc, tab3_100scc = st.tabs(["Column Chart", "Clustered Column Chart", "Stacked Column Chart", "Line Chart", "100% Stacked Column Chart"])
with tab0_column_chart:
    with st.expander('''Click to see my thoughts on the chart'''):
        st.markdown('''
            As mentioned in the Executive Summary, Immigration remained fairly constant from 2012 – 2019 but then took off 
            sharply after Johnson’s reforms in 2020, reaching unprecedented highs of 1.29M and 1.32M in 2022 and 2023 respectively.''')
    fig_cc_xyear_yallnationalities = px.bar(df1, x='Year', y=['All Nationalities'], labels={'value':'Number of Immigrants'}, title="Total Number of Immigrants", text_auto=True)
    st.plotly_chart(fig_cc_xyear_yallnationalities)
with tab4_ccc:
    with st.expander('''Click to see my thoughts on the chart'''):
        st.markdown('''
            The clustered column chart breaks immigration levels up by ‘Nationality’, allowing comparison of each group on a year-by-year level. This chart shows that 
            EU+ immigration levels dominated until 2019 when the tide began to turn, before dominating from 2021 onwards. In my opinion, ideally, from a 
            data viz point of view each group would be sorted in ascending order on a year-on-year basis, unfortunately, ‘plotly’ the underlying charting 
            engine does not allow for this option.''')
    fig4_ccc_xyear_yimmigrants_cnationality = px.bar(sorted_melted_df1, x='Year', y='Immigrants', color='Nationality', labels={'value':'Number of Immigrants'}, 
                                                        barmode='group', title="Total Number of Immigrants", text_auto=True)
    fig4_ccc_xyear_yimmigrants_cnationality.update_traces(textposition='outside', textfont_size=14)
    st.plotly_chart(fig4_ccc_xyear_yimmigrants_cnationality)
with tab1_scc:
    with st.expander('''Click to see my thoughts on the chart'''):
        st.markdown('''
            Similar to the clustered column chart however this chart focuses on how each group contributes proportionally to the total value. This chart allows the 
            observer to keep an eye on the total value while considering the proportional contribution of each group to the whole. Whereas the clustered column 
            chart does not allow the observer to keep an eye on the total, it does allow the observer to compare group differences easily. The stacked column chart is 
            useful but risks ‘information overload’ on the perceptive functions of the eye and mind.  
            Please also note that the ‘total values’ for the British section are omitted. This is because the aforementioned ‘plotly’ cannot squeeze the text into such 
            a tight space. This again is not ideal, and is a critique of the plotly charting engine.''')
    fig4_scc_xyear_yimmigratns_cnationality = px.bar(sorted_melted_df1, x='Year', y='Immigrants', color='Nationality', labels={'value':'Number of Immigrants'}, 
                                                        title="Total Number of Immigrants", text_auto=True)
    fig4_scc_xyear_yimmigratns_cnationality.update_traces(textposition='outside', textfont_size=12)
    fig4_scc_xyear_yimmigratns_cnationality.update_layout(uniformtext_minsize=12, uniformtext_mode='hide')
    st.plotly_chart(fig4_scc_xyear_yimmigratns_cnationality)
with tab2_lc:
    with st.expander('''Click to see my thoughts on the chart'''):
        st.markdown('''
            The line chart is the easiest on the eye and is most useful in looking at the trends of each group, both in isolation and in comparison with other groups. 
            The trend of the EU+ group is easily seen as increasing and dominating up to 2016  before decreasing and eventually tying with Non-EU+ in 2019 and 2020 and 
            decreasing to a minimum in 2022 and then stabilising around this minimum in 2023 and 2024. What will 2025 bring for this trend?
            In my opinion this chart is the best visual tool for the subsection of the data in question here. It loses in one area only slightly to the clustered column 
            chart which as mentioned in the ‘Stacked Column Chart’ section provides strong comparison between the groups, the horizontal comparison is easier on the eye 
            than vertical comparison. Although it is superior to the ‘Clustered Column Chart’ as the trends of each group are brought out so plainly, 
            the observer immediately gets deep insight into the data. Viola, the goal of data visualization has been achieved.''')
    positions1 = ['top left', 'middle center', 'bottom right']
    texts = suffix_k_and_M(sorted_melted_df1['Immigrants'].to_list(), asint=True)
    for i in [22, 23, 25, 26, 27, 28, 30, 31, 33, 34, 36, 37]:
        texts[i] = None

    fig1_lc_xyear_yimmigrants_cnationalites = px.line(sorted_melted_df1, x='Year', y='Immigrants', color='Nationality', labels={'value':'Number of Immigrants'}, 
                                                        title="Total Number of Immigrants", text=texts)
        
    fig1_lc_xyear_yimmigrants_cnationalites.update_traces(textposition='top left')

    #fig1_lc_xyear_yimmigrants_cnationalites.update_traces(textposition='bottom center', textfont_size=12)
    fig1_lc_xyear_yimmigrants_cnationalites.add_annotation(x=21, y=617000, text="Spike due to refugee schemes", showarrow=True)

    st.plotly_chart(fig1_lc_xyear_yimmigrants_cnationalites)
with tab3_100scc:
    with st.expander('''Click to see my thoughts on the chart'''):
        st.markdown('''
            As mentioned in the Executive Summary, Immigration remained fairly constant from 2012 – 2019 but then took off 
            sharply after Johnson’s reforms in 2020, reaching unprecedented highs of 1.29M and 1.32M in 2022 and 2023 respectively.''')
    fig5_100scc = go.Figure()
    fig5_100scc.add_trace(go.Bar(
        y=df1["British Percentage"],
        x=df1["Year"],
        name="British Percentage",
        text=df1["British Percentage"].astype(int),
        textposition='inside'
    ))
    fig5_100scc.add_trace(go.Bar(
        y=df1["Non-EU+ Percentage"],
        x=df1["Year"],
        name="Non-EU+ Percentage",
        text=df1['Non-EU+ Percentage'].astype(int),
        textposition='inside'
    ))
    fig5_100scc.add_trace(go.Bar(
        y=df1["EU+ Percentage"],
        x=df1["Year"],
        name="EU+ Percentage",
        text=df1['EU+ Percentage'].astype(int),
        textposition='inside'
    ))
        
    fig5_100scc.update_traces(textangle=0)
    fig5_100scc.update_layout(
        yaxis=dict(
        title_text="Immigration %",
        tickmode="array"),
        #autosize=False,
        #width=1000,
        #height=400,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        title={
            'text': "Immigration Percent",
            'y':0.96,
            'x':0.5,
            'xanchor': 'center',
            'yanchor': 'top'},
        uniformtext_minsize=12, uniformtext_mode='hide',
        barmode='stack')
    st.plotly_chart(fig5_100scc)

st.header("Immigration - 'Nationality' Analysis")
st.markdown("""
        This section looks at immigration by each ‘Nationality’. ‘Nationality’ being in inverted commas as really these are groups of nationalities and very 
        large ones at that. Many of the trends have already been discussed in the section above although it is beneficial to consider the ‘Nationalities’ of each group 
        independently.  
        **Click on the tabs below. 
        Beware the changing y-axis scales!**
        """)
tab_noneuplus_immigration, tab_euplus_immigration, tab_british_immgration = st.tabs(["Non-EU+ Immigration", "EU+ Immigration", "British Immigration"])
with tab_noneuplus_immigration:
    st.subheader("Non-EU+ Immigration")
    st.markdown("**Click on the Waterfall Chart tab to draw out the year-on-year differences.**")
    tab_noneu_immigration_bar, tab_noneu_immigration_waterfall = st.tabs(['Bar Chart', 'Waterfall Chart'])
    with tab_noneu_immigration_bar:
        st.markdown("""
        Notice the sharp increase in immigrants from non EU+ countries from 2020 onwards. This trend can be explained by the Ukrainian Regugee Scheme
        and the Hong Kong British Nationals Oversees scheme. Please [further down] for more information on the 'reasons for immigration'.  
        This trend lasts until 2022 when the rate of increase tappers off in 2023 and then decreases in 2024.
        """)
        #code 1
        fig4 = px.bar(df1, x='Year', y='Non-EU+', labels={'value':'Number of Immigrants'}, title='Non-EU+ + Number of Immigrants', text=suffix_k_and_M(df1['Non-EU+']))
        fig4.update_traces(textposition="outside")
        st.plotly_chart(fig4)

    # 1.1.2 Waterfall Chart ------------
    with tab_noneu_immigration_waterfall:
    # 1.1.2.1 Waterfall Chart Text ------------
        st.markdown('''
        #### Waterfall Chart
        Consider the waterfall chart below, which looks at Non-EU+ immigration to the UK.
        In case you are unfamiliar, a waterfall chart,  consists of columns which are either totals (in blue) or changes (positive in green and negative in red).  
        For example, in 2012 the number of immigrants from Non-EU+ countries was 230,000. In 2013 this number was 234,000. Hence the green intermediate column of 4,000 between the 2012 and 2013 values.
        The waterfall chart draws out the sharp year-on-year changes in the number of migrants coming to the UK from 'Non-EU+' countries from 2020 onwards.  
        ''' )
        # 1.1.2.2 Waterfall Chart Computation and Plotting ------------
        x1, y1, text1 = create_lists_for_waterfall('Non-EU+', 'Non-EU+ YoY Difference')
        text1 = suffix_k_and_M(text1)
        fig_waterfall1 = go.Figure(go.Waterfall(
            name = "Non-EU+ Migration", orientation = "v",
            measure = ["absolute", "relative", "total", "relative", "total", 
                    "relative", "total", "relative", "total", "relative", 
                    "total", "relative", "total", "relative", "total", 
                    "relative", "total", "relative", "total", "relative", 
                    "total", "relative", "total", "relative","total"],
            x = x1,
            y = y1,
            text=text1,
            textposition='auto'))
        fig_waterfall1.update_layout(
                title = "Non-EU+ Immigration",
                showlegend = False)

        fig_waterfall1.update_xaxes(
            tickvals=x1,
            ticktext=[str(int(x/2 + 12)) if x % 2 == 0 else "" for x in range(len(x1))])

        st.plotly_chart(fig_waterfall1)


# ----- 1.2 EU+ Immirgation -----
with tab_euplus_immigration:
    st.subheader("EU+ Immigration")
    st.markdown("""
    Notice the steady year-on-year decrease in immigrants from EU+ countries since 2016. The force behind this change is likely to be Brexit.
    """)
    st.markdown("**Click on the Waterfall Chart tab to draw out the year-on-year differences.**")
    tab_eu_immigration_bar, tab_eu_immigration_waterfall = st.tabs(['EU Immigration Bar Chart', 'EU Immigration Waterfall Chart'])
    # 1.2.1 EU+ Immirgation Bar Chart
    with tab_eu_immigration_bar:
        # code 1
        fig4 = px.bar(df1, x='Year', y='EU+', labels={'value':'Number of Immigrants'}, title='EU+ Number of Immigrants', text=suffix_k_and_M(df1['EU+']))
        fig4.update_traces(textposition="outside")
        st.plotly_chart(fig4)
        
    # 1.2.2 EU+ Immirgation Waterfall Chart
    with tab_eu_immigration_waterfall:
        st.markdown("""
        #### Waterfall chart
        Consider again the waterfall chart below to highlight the year-on-year changes.
        """)
        x2, y2, text1 = create_lists_for_waterfall('EU+', 'EU+ YoY Difference')
        text1 = suffix_k_and_M(text1)
        fig_waterfall2 = go.Figure(go.Waterfall(
            name = "Non-EU+ Migration", orientation = "v",
            measure = ["absolute", "relative", "total", "relative", "total", "relative",
                    "total", "relative", "total", "relative", "total", "relative",
                    "total", "relative", "total", "relative", "total", "relative",
                    "total", "relative", "total", "relative", "total", "relative",
                    "total"],
            x = x2,
            y = y2,
            text=text1,
            textposition='auto'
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
with tab_british_immgration:
    x3, y3, text1 = create_lists_for_waterfall('British', 'British YoY Difference')
    text1 = suffix_k_and_M(text1)
    st.subheader("British Immigration")
    st.markdown('''
    ''')
    st.markdown("**Click on the Waterfall Chart tab to draw out the year-on-year differences.**")
    tab_british_immigration_bar, tab_british_immigration_waterfall = st.tabs(['British Immigration Bar Chart', 'British Immigration Waterfall Chart'])
    with tab_british_immigration_bar:
        #code 1
        fig4 = px.bar(df1, x='Year', y='British', labels={'value':'Number of Immigrants'}, title='British Number of Immigrants', text=suffix_k_and_M(df1['British']))
        fig4.update_traces(textposition="outside")
        st.plotly_chart(fig4)

    with tab_british_immigration_waterfall:
        fig_waterfall3 = go.Figure(go.Waterfall(
            name = "Non-EU+ Migration", orientation = "v",
            measure = ["absolute", "relative", "total", "relative", "total", "relative",
                    "total", "relative", "total", "relative", "total", "relative",
                    "total", "relative", "total", "relative", "total", "relative",
                    "total", "relative", "total", "relative", "total", "relative",
                    "total"],
            x = x3,
            y = y3,
            text=text1,
            textposition='auto'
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
        dict(selector="th", props=[("background-color", "#F1F1F1"), ("color", "black"), ("font-size", "16px")])
    ]
styled_df1 = df1.style.set_table_styles(style_header())
st.table(styled_df1)

st.markdown("""---""")

# 1.5 ------ Immigration Reasons -------
# ---- Logic ----
df2 = pd.read_sql_query("SELECT * FROM immigration_reasons", conn)

reasons_all = ['Work (Main applicant)', 'Work (Dependent)', 'Study (Main applicant)', 'Study (Dependent)', 
              'Family (Def. 7)', 'Humanitarian (BNO Def. 8)', 'Humanitarian Resettlement (Def. 9)', 'Humanitarian (Ukraine Def. 9)', 'Asylum (Def. 11)',
              'Other (Def. 12)']

reasons_all_ordered = ['Study (Main applicant)', 'Work (Main applicant)', 'Work (Dependent)', 'Family (Def. 7)', 'Asylum (Def. 11)',
'Study (Dependent)', 'Humanitarian (Ukraine Def. 9)', 'Humanitarian (BNO Def. 8)', 'Other (Def. 12)', 'Humanitarian Resettlement (Def. 9)']

reasons_first_half = ['Study (Main applicant)', 'Work (Main applicant)', 'Work (Dependent)', 'Family (Def. 7)', 'Asylum (Def. 11)']
reasons_second_half = ['Study (Dependent)', 'Humanitarian (Ukraine Def. 9)', 'Other (Def. 12)', 'Humanitarian (BNO Def. 8)', 'Humanitarian Resettlement (Def. 9)']
reasons = [(r + ' Percentage') for r in reasons_all]

melted_df = pd.melt(
    df2,
    id_vars=['Flow', 'Year', 'All reasons'], 
    value_vars=['Work (Main applicant)', 'Work (Dependent)', 'Study (Main applicant)', 'Study (Dependent)', 
              'Family (Def. 7)', 'Humanitarian (BNO Def. 8)', 'Humanitarian Resettlement (Def. 9)', 'Humanitarian (Ukraine Def. 9)', 'Asylum (Def. 11)',
              'Other (Def. 12)'],
    var_name='Reason', 
    value_name ='Number of Immigrants'
)
melted_df['Year_(str)'] = melted_df["Year"].astype("string")

color_discrete_sequence_codes = ["#0068c9", "#ff2b2b", "#ffabab", "#FFB347", "#29b09d", "#83c9ff", "#3eb7a6", "#53bfb0","#69c7ba", "#d5dae5"]
reasons_first_half_df = melted_df[melted_df['Reason'].isin(reasons_first_half)]
reasons_second_half_df = melted_df[melted_df['Reason'].isin(reasons_second_half)]

# ---- Logic end ----
st.header("**Non-EU+ - Immigration Reasons**")
with st.expander("See for Immigration Reasons definitions:"):
    st.markdown("""
    **Definition**  
    **5**	Non-EU+ reason for migration: Work-related.  
        This includes work main applicants and dependants  
    **6**	Non-EU+ reason for migration: Study-related.  
        This includes study main applicants and dependants    
    **7**	Non-EU+ reason for migration: Family.    
        This includes all family-related visas.  
    **8**	 Non-EU+ reason for migration: Humanitarian British Nationals (Overseas).  
        Someone who was a British Overseas Territories citizen by connection with Hong Kong lost that citizenship on 30 June 1997, when sovereignty returned to China. 
        However, such a person was able to register as a British National (Overseas) (BN(O)) before 1 July 1997. For more information, see the Types of British 
        nationality guide on GOV.UK. On 31 January 2021, the UK launched a bespoke immigration route for BN(O) status holders and their families from Hong Kong.   
    **9**	Non-EU+ reason for migration: Humanitarian. Resettlement  
        Refugees are selected by the United Nations for resettlement, and transferred to the UK with the 
        agreement of the Home Office, where they receive refugee status on arrival. This data includes refugees on the UK Resettlement Scheme, Community Sponsorship Scheme, 
        Mandate Resettlement Scheme, Afghan Citizens Resettlement Scheme and Afghan Relocations and Assistance Policy.  
    **10**	Non-EU+ reason for migration: Humanitarian Ukraine.  
        People coming to the UK on a long-term basis via a Ukraine scheme. Find out more about these on GOV.UK.  
    **11**	Non-EU+ reason for migration: Asylum.  
        This refers to the long-term international migration of people who have applied (that is, made a claim) for asylum within a
        year of their arrival in the UK. It includes people who claimed asylum after arriving in the UK via a regular route and those who claimed after arriving 
        irregularly, for example, via small boats.  
    **12**	Non-EU+ reason for migration: Other.  
        Other  reasons for immigration in table 3a and 3b refer to all reasons other than work-related, study-related, asylum or 
        humanitarian resettlement. 
        Other reasons for immigration in table 4 include those who arrived on administrative, settlement, visit or other visas.
    """
    )
# ------ Number of Immigrants by Reason ---------
st.markdown("""
The following section reveals why migrants come to the UK. There is some debate over whether or not students who come to the UK to study should contribute to long term
immigration figrures since they only stay in the UK for a definite period of time. Although based on the defintion given by the UN they are considered to be migrants.
Depending on the research question, it may be beneficial to remove these figures and divide migration into two groups, migration with intention to leave the country
and migration with intention to stay.
""")
st.subheader("""Aggregated Number of Immigrants""")
st.markdown("""  
The chart below shows the summed total Number of Immigrants coming into the UK across a six year period.  
The chart orders, from highest to lowest, the reasons why migrants come to the UK. 
Study (Main applicant) being the highest and Humanitarian Resettlement being the lowest.  
Study (Main applicant) stands isolated from the other reasons with 1.308M people coming to the UK for this reason. That's roughly double the second highest reason
Work (Main applicant), standing at 675K. Precisely, there is a 93.8'%' increase from 675K to 1.308M, a 100'%' increase would be double. 
The order revealed here is useful in discecting the clustered graphs below into two graphs, see the section below.
""")
df_sum_reason_across_year = melted_df.groupby("Reason")["Number of Immigrants"].sum().reset_index()

fig_sum_reason_across_year = px.bar(df_sum_reason_across_year, x="Reason", y="Number of Immigrants", text=suffix_k_and_M(df_sum_reason_across_year["Number of Immigrants"].to_list()))
fig_sum_reason_across_year.update_layout(xaxis=dict(categoryorder='total descending'))
fig_sum_reason_across_year.update_traces(textposition='auto')
st.plotly_chart(fig_sum_reason_across_year)



st.header("""Number of Immigrants by Reason - Overview""")

st.header("Small Multiples - Immigratns by Year Across Reasons")
fig_sm_xyear_yimmigrants_smcolreason = px.bar(melted_df, x='Year', y='Number of Immigrants', color='Reason', facet_col='Reason', text_auto=True, 
                                              facet_col_wrap=5, height=900,
                                                category_orders={
                                                    'Year'  : ['19', '20', '21', '22', '23', '24'],
                                                    'Reason' : reasons_all_ordered
                                                },
                                                color_discrete_sequence=["#0068c9", "#ff2b2b", "#ffabab", "#FFB347", "#29b09d",\
                                                "#83c9ff", "#3eb7a6", "#53bfb0","#69c7ba",  "#d5dae5"])
fig_sm_xyear_yimmigrants_smcolreason.update_layout(legend=dict(orientation="h", yanchor="bottom", y=1.1, xanchor="center", x=0.5),)
for reason,annotation in zip(reasons_second_half + reasons_first_half, fig_sm_xyear_yimmigrants_smcolreason.layout.annotations):
    annotation.text = "Reason - " + reason

st.plotly_chart(fig_sm_xyear_yimmigrants_smcolreason)
st.divider()

# Immigration Reason Table
st.subheader('Immigration Reasons Table')
st.table(df2[['Flow', 'Year', 'All reasons', 'Work (Main applicant)', 'Work (Dependent)', 'Study (Main applicant)', 'Study (Dependent)', 
              'Family (Def. 7)', 'Humanitarian (BNO Def. 8)', 'Humanitarian Resettlement (Def. 9)', 'Humanitarian (Ukraine Def. 9)', 'Asylum (Def. 11)',
              'Other (Def. 12)']])



st.table(df2[['Flow', 'Year'] + [reason + ' Percentage' for reason in 
                                ['Work (Main applicant)', 'Work (Dependent)', 'Study (Main applicant)', 'Study (Dependent)', 
                                 'Family (Def. 7)', 'Humanitarian (BNO Def. 8)', 'Humanitarian Resettlement (Def. 9)', 'Humanitarian (Ukraine Def. 9)', 'Asylum (Def. 11)',
                                  'Other (Def. 12)']]])


# 1.6 ---------- Immigration Age groups and sexes -------------
st.markdown("# Non EU+ Immigration Age Groups and Sexes for 2024")
st.markdown("Below show detail for the number of migrants broken down by age group and sex")

df3 = pd.read_sql_query("SELECT * FROM immigration_sex_all", conn).drop(0)
df4 = pd.read_sql_query("SELECT * FROM immigration_sex_male", conn).drop(0)
df5 = pd.read_sql_query("SELECT * FROM immigration_sex_female", conn).drop(0)


tab_immigration_xage, tab_immigration_xage_csex = st.tabs(["Immigation Column Chart by Age", "Immigration Clustered Column Chart by Age and Sex"])

with tab_immigration_xage:
    fig9 = px.bar(df3, x='Age band', y='Immigration', labels={'Immigration':'Number of Immigrants'}, title="Total Number of Immigrants by Age (Both Sexes)",  text_auto=True)
    st.plotly_chart(fig9)

with tab_immigration_xage_csex:
    fig12 = go.Figure()
    fig12.add_trace(
        go.Bar(
            x=df4['Age band'],
            y=df4['Immigration'],
            name="Male",
            text=suffix_k_and_M(df4['Immigration'].to_list()),
        )
    )
    fig12.add_trace(
        go.Bar(
            x=df5['Age band'],
            y=df5['Immigration'],
            name="Female",
            text=suffix_k_and_M(df5['Immigration'].to_list()),
            marker_color='pink'
        )
    )
    fig12.update_layout(
        yaxis=dict(
            title_text = "Number of Immigrants",
            tickmode = "array"
        ),
        title={
                'text': "Immigration by Sex and Age Group",
                'y':0.96,
                'x':0.5,
                'xanchor': 'center',
                'yanchor': 'top'},
        barmode='group'
        )

    st.plotly_chart(fig12)

tab_names = ["Immigration Table Age and Both Sexes", "Immigration Table Age Male", "Immigration Table Age Female"]
tab_immigration_table_age_sexes, tab_immigration_table_age_male, tab_immigration_table_age_female = st.tabs(tab_names)
with tab_immigration_table_age_sexes:
    st.table(df3)
with tab_immigration_table_age_male:
    st.table(df4)
with tab_immigration_table_age_female:
    st.table(df5)

conn.close()
# 30. ----------- Hide Rainbow Bannner -------
hide_st_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            </style>
            """
st.markdown(hide_st_style, unsafe_allow_html=True)