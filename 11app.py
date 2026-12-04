#step-1 importing a library
import streamlit as st
import pandas as pd

#step-2 create a application title
st.title('data visualization application')

#step-3 create sample dataset
data={
    'month':['january','februaru','march','april','may'],
    'sales':[10000,15000,12000,20000,25000]
}

#step-4 create dataframe
df=pd.DataFrame(data)

# step-5 display dataset
st.subheader('original dataset')
st.dataframe(df)

#step-6 create bar chart
st.subheader('sales bar chart')

st.bar_chart(
    df,
    x='month',
    y='sales'
)

st.line_chart(
    df,
    x='month',
    y='sales'
)

st.area_chart(
    df,
    x='month',
    y='sales'
)

st.scatter_chart(
    df,
    x='month',
    y='sales'
)