# Single selctor Immigrants by Reason for selected year.
year_choice = st.selectbox("Choose a year:", sorted(melted_df["Year"].unique()))
filtered = melted_df.query("Year == @year_choice")
fig13 = px.bar(filtered, x='Reason', y='Number of Immigrants', labels={'value':'Number of Immigrants'}, title="Total Number of Immigrants 20" + str(year_choice))
fig13.update_layout(xaxis=dict(categoryorder='total descending'))
st.plotly_chart(fig13)

# Multiselect for filtering by Reason
st.subheader("Multiselect years by reason")
selected_years = st.multiselect(
    "Select Year(s):",
    options=melted_df["Year"].unique(),
    default=[19, 20, 21]
)
selected_reasons = st.multiselect(
    "Select Reason(s):",
    options=melted_df["Reason"].unique(),
    default=['Study (Main applicant)', 'Work (Main applicant)']
)

# Filter dataframe
filtered = melted_df.query("Year in @selected_years and Reason in @selected_reasons")

# Create clustered column chart (swap x and color)
fig_multiselect_xreason_yimmigrants_coloryear = px.bar(
    filtered,
    x="Reason",                      # Reason on x-axis
    y="Number of Immigrants",
    color="Year_(str)",              # Years as grouped colors
    barmode="group",                 # clustered/grouped bars
    title="Number of Immigrants (Clustered Column)",
    color_discrete_sequence=[
        "#0068c9", "#ff2b2b", "#ffabab", "#FFB347", 
        "#29b09d", "#83c9ff", "#3eb7a6", "#53bfb0",
        "#69c7ba", "#d5dae5"
    ]
)

fig_multiselect_xreason_yimmigrants_coloryear.update_layout(xaxis=dict(categoryorder='total descending'))
st.plotly_chart(fig_multiselect_xreason_yimmigrants_coloryear, use_container_width=True)
st.divider()


# Number of Immigrants by Reason for a given year
st.header("""Number of Immigrants by Reason for a given Year""")
tab_xreason_ymigrants_c2019, tab_xreason_ymigrants_c2020, tab_xreason_ymigrants_c2021,\
      tab_xreason_ymigrants_c2022, tab_xreason_ymigrants_c2023, tab_xreason_ymigrants_c2024 = st.tabs(['2019', '2020', '2021', '2022', '2023', '2024'])
with tab_xreason_ymigrants_c2019:
    df_single_year = melted_df.query("Year == 19")
    fig13 = px.bar(df_single_year, x='Reason', y='Number of Immigrants', labels={'value':'Number of Immigrants'}, text_auto=True,
                   title="Total Number of Immigrants 2019", color='Reason',
                   category_orders={
                        'Reason' : reasons_all_ordered
                        },
                   color_discrete_sequence=["#0068c9", "#ff2b2b", "#ffabab", "#FFB347", "#29b09d",\
                                          "#83c9ff", "#3eb7a6", "#53bfb0","#69c7ba",  "#d5dae5"])
    fig13.update_layout(xaxis=dict(categoryorder='total descending'))
    
    st.plotly_chart(fig13)
with tab_xreason_ymigrants_c2020:
    df_single_year = melted_df.query("Year == 20")
    fig13 = px.bar(df_single_year, x='Reason', y='Number of Immigrants', labels={'value':'Number of Immigrants'}, title="Total Number of Immigrants 2020", color='Reason', text_auto=True,
                   category_orders={
                        'Reason' : reasons_all_ordered
                        },
                   color_discrete_sequence=["#0068c9", "#ff2b2b", "#ffabab", "#FFB347", "#29b09d",\
                                          "#83c9ff", "#3eb7a6", "#53bfb0","#69c7ba",  "#d5dae5"]
    )
    fig13.update_layout(xaxis=dict(categoryorder='total descending'))
    st.plotly_chart(fig13)
with tab_xreason_ymigrants_c2021:
    df_single_year = melted_df.query("Year == 21")
    fig13 = px.bar(df_single_year, x='Reason', y='Number of Immigrants', labels={'value':'Number of Immigrants'}, title="Total Number of Immigrants 2021", color='Reason', text_auto=True,
                   category_orders={
                        'Reason' : reasons_all_ordered
                        },
                   color_discrete_sequence=["#0068c9", "#ff2b2b", "#ffabab", "#FFB347", "#29b09d",\
                                          "#83c9ff", "#3eb7a6", "#53bfb0","#69c7ba",  "#d5dae5"]
    )
    fig13.update_layout(xaxis=dict(categoryorder='total descending'))
    st.plotly_chart(fig13)
with tab_xreason_ymigrants_c2022:
    df_single_year = melted_df.query("Year == 22")
    fig13 = px.bar(df_single_year, x='Reason', y='Number of Immigrants', labels={'value':'Number of Immigrants'}, title="Total Number of Immigrants 2022", color='Reason', text_auto=True,
                   category_orders={
                        'Reason' : reasons_all_ordered
                        },
                   color_discrete_sequence=["#0068c9", "#ff2b2b", "#ffabab", "#FFB347", "#29b09d",\
                                          "#83c9ff", "#3eb7a6", "#53bfb0","#69c7ba",  "#d5dae5"])
    fig13.update_layout(xaxis=dict(categoryorder='total descending'))
    st.plotly_chart(fig13)
col5, col6 = st.columns(2)
with tab_xreason_ymigrants_c2023:
    df_single_year = melted_df.query("Year == 23")
    fig13 = px.bar(df_single_year, x='Reason', y='Number of Immigrants', labels={'value':'Number of Immigrants'}, title="Total Number of Immigrants 2023", color='Reason', text_auto=True,
                   category_orders={
                        'Reason' : reasons_all_ordered
                        },
                   color_discrete_sequence=["#0068c9", "#ff2b2b", "#ffabab", "#FFB347", "#29b09d",\
                                          "#83c9ff", "#3eb7a6", "#53bfb0","#69c7ba",  "#d5dae5"])
    fig13.update_layout(xaxis=dict(categoryorder='total descending'))
    st.plotly_chart(fig13)
with tab_xreason_ymigrants_c2024:
    df_single_year = melted_df.query("Year == 24")
    fig13 = px.bar(df_single_year, x='Reason', y='Number of Immigrants', labels={'value':'Number of Immigrants'}, text_auto=True,
                    title="Total Number of Immigrants 2024", color='Reason',
                   category_orders={
                        'Reason' : reasons_all_ordered
                        },
                   color_discrete_sequence=["#0068c9", "#ff2b2b", "#ffabab", "#FFB347", "#29b09d",\
                                          "#83c9ff", "#3eb7a6", "#53bfb0","#69c7ba",  "#d5dae5"]
    )
    fig13.update_layout(xaxis=dict(categoryorder='total descending'))
    st.plotly_chart(fig13)
st.divider()

# ------ Number of Immigrants by Year for a given Reason -----
st.header("""Number of Immigrants by Year for a given Reason""")
color_codes_dictionary = {}
for i in range(0, len(reasons_all_ordered)):
    color_codes_dictionary.update({reasons_all_ordered[i] : color_discrete_sequence_codes[i]})

# reasons_all_ordered = ['Study (Main applicant)', 'Work (Main applicant)', 'Work (Dependent)', 'Family (Def. 7)', 'Asylum (Def. 11)',
#'Study (Dependent)', 'Humanitarian (Ukraine Def. 9)', 'Humanitarian (BNO Def. 8)', 'Humanitarian Resettlement (Def. 9)', 'Other (Def. 12)']
i = 0
tab1_study_main, tab2_work_main, tab3_work_dependent_, tab_family, tab_asylum, tab6_study_dependent,\
    tab7_ukraine, tab8_bno, tab_resettlement, tab_other = st.tabs([reason for reason in reasons_all_ordered])
with tab1_study_main:
    t = "Total Number of Immigrants: "  + reasons_all_ordered[i]
    fig8 = px.bar(df2, x='Year', y=reasons_all_ordered[i], labels={'value':'Number of Immigrants'}, color_discrete_sequence=[color_codes_dictionary[reasons_all_ordered[i]]], title=t, text_auto=True)
    fig8.update_yaxes(title='', range=[0, 300000], tickmode='linear', tick0=0, 
                            dtick=50000, showgrid=True, zeroline=True
            )
    fig8.update_xaxes(title='', tickmode='array', tickvals=[i for i in range(19,26)]
            )
    st.plotly_chart(fig8)
    i += 1
with tab2_work_main:
    t = "Total Number of Immigrants: "  + reasons_all_ordered[i]
    fig8 = px.bar(df2, x='Year', y=reasons_all_ordered[i], labels={'value':'Number of Immigrants'}, color_discrete_sequence=[color_codes_dictionary[reasons_all_ordered[i]]], title=t, text_auto=True)
    fig8.update_yaxes(title='', range=[0, 300000], tickmode='linear', tick0=0, 
                            dtick=50000, showgrid=True, zeroline=True
            )
    fig8.update_xaxes(title='', tickmode='array', tickvals=[i for i in range(19,26)]
            )
    st.plotly_chart(fig8)
    i += 1
with tab3_work_dependent_:
    t = "Total Number of Immigrants: "  + reasons_all_ordered[i]
    fig8 = px.bar(df2, x='Year', y=reasons_all_ordered[i], labels={'value':'Number of Immigrants'}, color_discrete_sequence=[color_codes_dictionary[reasons_all_ordered[i]]], title=t, text_auto=True)
    fig8.update_yaxes(title='', range=[0, 300000], tickmode='linear', tick0=0, 
                            dtick=50000, showgrid=True, zeroline=True
            )
    fig8.update_xaxes(title='', tickmode='array', tickvals=[i for i in range(19,26)]
            )
    st.plotly_chart(fig8)
    i += 1

with tab_family:
    t = "Total Number of Immigrants: "  + reasons_all_ordered[i]
    fig8 = px.bar(df2, x='Year', y=reasons_all_ordered[i], labels={'value':'Number of Immigrants'}, color_discrete_sequence=[color_codes_dictionary[reasons_all_ordered[i]]], title=t, text_auto=True)
    fig8.update_yaxes(title='', range=[0, 300000], tickmode='linear', tick0=0, 
                            dtick=50000, showgrid=True, zeroline=True
            )
    fig8.update_xaxes(title='', tickmode='array', tickvals=[i for i in range(19,26)]
            )
    st.plotly_chart(fig8)
    i += 1

with tab_asylum:
    t = "Total Number of Immigrants: "  + reasons_all_ordered[i]
    fig8 = px.bar(df2, x='Year', y=reasons_all_ordered[i], labels={'value':'Number of Immigrants'}, color_discrete_sequence=[color_codes_dictionary[reasons_all_ordered[i]]], title=t, text_auto=True)
    fig8.update_yaxes(title='', range=[0, 300000], tickmode='linear', tick0=0, 
                            dtick=50000, showgrid=True, zeroline=True
            )
    fig8.update_xaxes(title='', tickmode='array', tickvals=[i for i in range(19,26)]
            )
    st.plotly_chart(fig8)
    i += 1

with tab6_study_dependent:
    t = "Total Number of Immigrants: "  + reasons_all_ordered[i]
    fig8 = px.bar(df2, x='Year', y=reasons_all_ordered[i], labels={'value':'Number of Immigrants'}, color_discrete_sequence=[color_codes_dictionary[reasons_all_ordered[i]]], title=t, text_auto=True)
    fig8.update_yaxes(title='', range=[0, 300000], tickmode='linear', tick0=0, 
                            dtick=50000, showgrid=True, zeroline=True
            )
    fig8.update_xaxes(title='', tickmode='array', tickvals=[i for i in range(19,26)]
            )
    st.plotly_chart(fig8)
    i += 1
with tab7_ukraine:
    t = "Total Number of Immigrants: "  + reasons_all_ordered[i]
    fig8 = px.bar(df2, x='Year', y=reasons_all_ordered[i], labels={'value':'Number of Immigrants'}, color_discrete_sequence=[color_codes_dictionary[reasons_all_ordered[i]]], title=t, text_auto=True)
    fig8.update_yaxes(title='', range=[0, 300000], tickmode='linear', tick0=0, 
                            dtick=50000, showgrid=True, zeroline=True
            )
    fig8.update_xaxes(title='', tickmode='array', tickvals=[i for i in range(19,26)]
            )
    st.plotly_chart(fig8)
    i += 1
with tab8_bno:
    t = "Total Number of Immigrants: "  + reasons_all_ordered[i]
    fig8 = px.bar(df2, x='Year', y=reasons_all_ordered[i], labels={'value':'Number of Immigrants'}, color_discrete_sequence=[color_codes_dictionary[reasons_all_ordered[i]]], title=t, text_auto=True)
    fig8.update_yaxes(title='', range=[0, 300000], tickmode='linear', tick0=0, 
                            dtick=50000, showgrid=True, zeroline=True
            )
    fig8.update_xaxes(title='', tickmode='array', tickvals=[i for i in range(19,26)]
            )
    st.plotly_chart(fig8)
    i += 1
with tab_resettlement:
    t = "Total Number of Immigrants: "  + reasons_all_ordered[i]
    fig8 = px.bar(df2, x='Year', y=reasons_all_ordered[i], labels={'value':'Number of Immigrants'}, color_discrete_sequence=[color_codes_dictionary[reasons_all_ordered[i]]], title=t, text_auto=True)
    fig8.update_yaxes(title='', range=[0, 300000], tickmode='linear', tick0=0, 
                            dtick=50000, showgrid=True, zeroline=True
            )
    fig8.update_xaxes(title='', tickmode='array', tickvals=[i for i in range(19,26)]
            )
    st.plotly_chart(fig8)
    i += 1
with tab_other:
    t = "Total Number of Immigrants: "  + reasons_all_ordered[i]
    fig8.update_yaxes(title='', range=[0, 300000], tickmode='linear', tick0=0, 
                            dtick=50000, showgrid=True, zeroline=True
            )
    fig8.update_xaxes(title='', tickmode='array', tickvals=[i for i in range(19,26)]
            )
    fig8 = px.bar(df2, x='Year', y=reasons_all_ordered[i], labels={'value':'Number of Immigrants'}, color_discrete_sequence=[color_codes_dictionary[reasons_all_ordered[i]]], title=t, text_auto=True)
    st.plotly_chart(fig8)
st.divider()

st.header("Small Multiples - Immigrants by Reasons Across Year")
fig_sm_xreason_yimmigrants_smcolyear = px.bar(melted_df, x='Reason', y='Number of Immigrants', color='Reason', facet_col='Year', facet_col_wrap=3, height=900, text_auto=True, 
                                              category_orders={
                                                    'Reason' : reasons_all_ordered
                                                },
                                              color_discrete_sequence=["#0068c9", "#ff2b2b", "#ffabab", "#FFB347", "#29b09d",\
                                                "#83c9ff", "#3eb7a6", "#53bfb0","#69c7ba",  "#d5dae5"])
fig_sm_xreason_yimmigrants_smcolyear.update_yaxes(title='', range=[0, 300000], tickmode='linear', tick0=0, 
                            dtick=50000, showgrid=True, zeroline=True)
fig_sm_xreason_yimmigrants_smcolyear.update_xaxes(title='', tickmode='array', tickvals=[i for i in range(19,26)])

for year,annotation in zip(["2022", "2023", "2024", "2019", "2020", "2021"], fig_sm_xreason_yimmigrants_smcolyear.layout.annotations):
    annotation.text = "Year - " + year
st.plotly_chart(fig_sm_xreason_yimmigrants_smcolyear)
st.divider()

# Immigration By Reasons Original Graphs
tab6, tab4, tab5 = st.tabs(["Clustered Column Chart", "Line Chart", "100% Stacked Column Chart"])
with tab6:
    st.subheader('Number of Immigrants (Clustered Column)')
    with st.expander("Click to Read More about the Data Visualization of the Charts Below:"):
        st.markdown("""
        The clustered charts below are ordered according to the order revealed in the section above. 
        An ordered list of reasons is given as follows:   
        'Study (Main applicant)', 'Work (Main applicant)' 'Work (Dependent)', 'Family (Def. 7)', 'Asylum (Def. 11)',  
        'Study (Dependent)', 'Humanitarian (Ukraine Def. 9)', 'Humanitarian (BNO Def. 8)', 'Humanitarian Resettlement (Def. 9)', 'Other (Def. 12)'.  
        The clustered charts below show ten reasons a piece. This is a lot for  the eye to handle. Therefore I have created split the chart in two
        and placed them side-by-side with a fixed scale to allow for comparrison.
        Notice the colour scheme has purpose. Reasons related to study are given in blue.
        Study (Main applicant) is given in a darker blue while Study (Dependent)
        is given in a lighter blue. Simiarily, Work (Main applicant) and Work (Dependent) are coloured by a darker red and lighter red (peachy pink). All
        the humanitarian reason are colour coded in green monochromatic scale to illustrate they belong to the same group. Both family, in yellow, and other, in grey
        are given distinct colours to show they are not related to each other or any of the other reasons.
        """)
    
    with st.expander("Click to Read More about the Analysis of the Chart Below:"):
        st.markdown("""
        The number of international students coming to the UK rose from 112,000 in 2019 to 224,000 in 2021, then to 321,000 in 2022.
        The number of dependents on international students also rose from 9,000 in 2019 to 38,000 in 2021, and 104,000 in 2022.  
       Migrants coming to the UK for work and their also follows a simmilar pattern, 62,000 and 37,000 respectively in 2019 and then 221,000 and 230,000 in 2023.
        """)
    with st.expander("Example of Poor Data Viz"):
        fig8_ccc_xyear_yimmigrants_creason = px.bar(melted_df, x='Year_(str)', y='Number of Immigrants', color='Reason', labels={'Year_(str)':'Year'}, text_auto=True,
                    barmode='group',
                    category_orders={
                            'Year_(str)'  : ['19', '20', '21', '22', '23', '24'],
                            'Reason' : reasons_all_ordered
                            },
                    color_discrete_sequence=["#0068c9", "#ff2b2b", "#ffabab", "#FFB347", "#29b09d",\
                                            "#83c9ff", "#3eb7a6", "#53bfb0","#69c7ba",  "#d5dae5"]
        )
        fig8_ccc_xyear_yimmigrants_creason.update_traces(textposition='outside', textfont_size=12)
        fig8_ccc_xyear_yimmigrants_creason.update_layout(
                    legend=dict(orientation="h", yanchor="bottom", y=1.1, xanchor="center", x=0.5),
                    xaxis=dict(type="category"),
                    height=400
        )
        st.plotly_chart(fig8_ccc_xyear_yimmigrants_creason)

        col1, col2 = st.columns(2)
        with col1:
            with st.container():
                fig14 = px.bar(reasons_first_half_df, x='Year_(str)', y="Number of Immigrants", color='Reason', barmode='group', labels={'Year_(str)':'Year'}, text_auto=True,
                            color_discrete_sequence=["#0068c9", "#ff2b2b", "#ffabab", "#FFB347", "#29b09d"],
                            category_orders={
                            'Year_(str)'  : ['19', '20', '21', '22', '23', '24'],
                            'Reason' : ['Study (Main applicant)', 'Work (Main applicant)', 'Work (Dependent)', 'Family (Def. 7)', 'Asylum (Def. 11)']
                            }
                )
                fig14.update_yaxes(title='', range=[0, 300000], tickmode='linear', tick0=0, 
                                dtick=50000, showgrid=True, zeroline=True
                )
                fig14.update_xaxes(title='', tickmode='array', tickvals=[i for i in range(19,26)]
                )
                fig14.update_traces(textposition='outside', textfont_size=12)
                fig14.update_layout(
                    legend=dict(
                    orientation="v",     # Horizontal layout
                    yanchor="top",    # Anchor the legend's y position to the bottom of the legend box
                    y=-0.4,               # Position it slightly above the chart (1.0 is top edge)
                    xanchor="center",    # Anchor the x position to the center of the legend box
                    x=0.5                # Center it horizontally
                    ),
                    xaxis=dict(
                        type="category"
                    ),
                    height=400
                )
                st.plotly_chart(fig14, use_container_width=True)
        with col2:
            with st.container():
                fig14 = px.bar(reasons_second_half_df, x='Year_(str)', y="Number of Immigrants", color='Reason', labels={'Year_(str)':'Year'}, text_auto=True,
                            title="", barmode='group',
                            color_discrete_sequence=["#83c9ff", "#3eb7a6", "#53bfb0","#69c7ba",  "#d5dae5"],
                            category_orders={
                            'Year_(str)'  : ['19', '20', '21', '22', '23', '24'],
                            'Reason' : ['Study (Dependent)', 'Humanitarian (Ukraine Def. 9)', 'Humanitarian (BNO Def. 8)', 
                                        'Humanitarian Resettlement (Def. 9)', 'Other (Def. 12)']
                                    }
                )
                fig14.update_yaxes(title='', range=[0, 300000], tickmode='linear', tick0=0, 
                                dtick=50000, showgrid=True, zeroline=True
                )
                fig14.update_xaxes(title='', tickmode='array', tickvals=[i for i in range(19,26)]
                )
                fig14.update_traces(textposition='outside', textfont_size=12)
                fig14.update_layout(
                    legend=dict(
                    orientation="v",     # Horizontal layout
                    yanchor="top",    # Anchor the legend's y position to the bottom of the legend box
                    y=-0.4,               # Position it slightly above the chart (1.0 is top edge)
                    xanchor="center",    # Anchor the x position to the center of the legend box
                    x=0.5                # Center it horizontally
                    ),
                    xaxis=dict(
                        type="category"
                    ),
                    height=400
                )
                st.plotly_chart(fig14, use_container_width=True)

with tab4:
    fig7 = px.line(df2, x='Year', y=reasons_all, labels={'value':'Number of Immigrants'}, title="Total Number of Immigrants")
    st.plotly_chart(fig7)
with tab5:
    fig6 = go.Figure()
    for reason in reasons:
        fig6.add_trace(go.Bar(
            y=df2[reason],
            x=df2["Year"],
            name=reason
        ))
    fig6.update_layout(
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
            barmode='stack'
        )
    st.plotly_chart(fig6)


st.divider()