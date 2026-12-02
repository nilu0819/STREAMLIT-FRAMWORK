# Step 1: Import libraries
import streamlit as st
import pandas as pd

# Step 2: Configure application
st.set_page_config(
    page_title="Data Visualization Dashboard",
    layout="wide"
)

# Step 3: Create application title
st.title("Interactive Data Visualization Dashboard")

# Step 4: Create sample dataset
data = {
    "month": ["January", "February", "March", "April", "May","jun","july"],
    "sales": [10000, 15000, 12000, 20000, 25000,30001,27000]
}

# Step 5: Create DataFrame
df = pd.DataFrame(data)

# Step 6: Display original dataset
st.subheader("Original Dataset")
st.dataframe(df)

# Step 7: Create metrics
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Sales", df["sales"].sum())

with col2:
    st.metric("Average Sales", df["sales"].mean())

with col3:
    st.metric("Maximum Sales", df["sales"].max())

# Step 8: Create sidebar
st.sidebar.title("Chart Settings")

# Step 9: Select chart type
chart_type = st.sidebar.selectbox(
    "Select Chart Type",
    ["Bar Chart", "Line Chart", "Area Chart", "Scatter Chart"]
)

# Step 10: Select X-axis
x_axis = st.sidebar.selectbox(
    "Select X-axis",
    df.columns.tolist()
)

# Step 11: Select Y-axis
y_axis = st.sidebar.selectbox(
    "Select Y-axis",
    df.select_dtypes(include="number").columns.tolist()
)

# Step 12: Display selected chart
st.subheader(chart_type)

if chart_type == "Bar Chart":
    st.bar_chart(df, x=x_axis, y=y_axis)

elif chart_type == "Line Chart":
    st.line_chart(df, x=x_axis, y=y_axis)

elif chart_type == "Area Chart":
    st.area_chart(df, x=x_axis, y=y_axis)

elif chart_type == "Scatter Chart":
    st.scatter_chart(df, x=x_axis, y=y_axis)