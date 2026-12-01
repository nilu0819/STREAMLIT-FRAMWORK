# Step 1: Import libraries
import streamlit as st
import pandas as pd

# Step 2: Create application title
st.title("Interactive Data Filtering")

# Step 3: Upload CSV file
upload_file = st.file_uploader(
    "Upload your CSV file",
    type=["csv"]
)

# Step 4: Check whether file is uploaded
if upload_file is not None:

    # Step 5: Read CSV file using exception handling
    try:
        df = pd.read_csv(upload_file, encoding="utf-8")

    except UnicodeDecodeError:
        upload_file.seek(0)
        df = pd.read_csv(upload_file, encoding="latin1")

    # Step 6: Display original dataset
    st.subheader("Original Dataset")
    st.dataframe(df)

    # Step 7: Select column
    selected_column = st.selectbox(
        "Select column",
        df.columns.tolist()
    )

    # Step 8: Select value
    selected_value = st.selectbox(
        "Select value",
        df[selected_column].dropna().unique()
    )

    # Step 9: Filter dataset
    filtered_df = df[
        df[selected_column] == selected_value
    ]

    # Step 10: Display filtered dataset
    st.subheader("Filtered Dataset")
    st.dataframe(filtered_df)

    # Step 11: Display total records
    st.write("Total records:", filtered_df.shape[0])