import pandas as pd #Letra b)
import plotly.express as px
import streamlit as st
st.set_page_config(page_title='DashCovid', layout='wide')
df = pd.read_csv('WHO_time_series.csv')
df['Date_reported'] = pd.to_datetime(df['Date_reported'])
st.title('DASHCOVID: Um dashboard sobre dados de Covid-19 - Ano 2020')
fig1 = px.line(df, x = 'Date_reported', y = 'Cumulative_cases',
               color = 'Country', title = 'Número de casos por país')
fig1.update_layout(xaxis_title='Data', yaxis_title='Número de Casos Acumulados',
                   title_font_size=30)
fig1.show()
st.plotly_chart(fig1, use_container_width=True)
