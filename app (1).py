import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Sales KPI Dashboard", layout="wide")
st.title("Sales KPI Dashboard")

uploaded_file = st.file_uploader("Upload Excel File", type=["xlsx"])

if uploaded_file:
    df = pd.read_excel(uploaded_file)
    required_columns=["Country","Product"," Sales","Profit","Discounts","Gross Sales","Month Name"]
    missing=[c for c in required_columns if c not in df.columns]
    if missing:
        st.error(f"Missing columns: {missing}")
        st.stop()
    df['Profit Margin']=(df['Profit']/df[' Sales'])*100
    df['Discount %']=(df['Discounts']/df['Gross Sales'])*100
    def classify(row):
        if row['Profit']<0:return 'Loss-Making'
        if row['Profit Margin']>20:return 'Healthy'
        if row['Profit Margin']>=10:return 'Warning'
        return 'Critical'
    df['Status']=df.apply(classify,axis=1)
    countries=st.sidebar.multiselect('Country',df['Country'].unique(),default=df['Country'].unique())
    products=st.sidebar.multiselect('Product',df['Product'].unique(),default=df['Product'].unique())
    filtered=df[df['Country'].isin(countries)&df['Product'].isin(products)]
    sales=filtered[' Sales'].sum(); profit=filtered['Profit'].sum()
    margin=(profit/sales*100) if sales else 0
    c1,c2,c3,c4=st.columns(4)
    c1.metric('Sales',f'${sales:,.0f}')
    c2.metric('Profit',f'${profit:,.0f}')
    c3.metric('Margin',f'{margin:.2f}%')
    c4.metric('Avg Discount',f"{filtered['Discount %'].mean():.2f}%")
    st.plotly_chart(px.bar(filtered.groupby('Country')['Profit'].sum().reset_index(),x='Country',y='Profit'),use_container_width=True)
    st.plotly_chart(px.bar(filtered.groupby('Product')[' Sales'].sum().reset_index(),x='Product',y=' Sales'),use_container_width=True)
    st.plotly_chart(px.pie(filtered,names='Status'),use_container_width=True)
