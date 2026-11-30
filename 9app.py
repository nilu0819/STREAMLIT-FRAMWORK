# step-1 importing a library
import streamlit as st
import pandas as pd

# step-2 create application title
st.title('csv file reader')

#ste-3 create file uploader
upload_file=st.file_uploader(
    'upload file csv file',
    type=['Csv']
)

#step-4 check whethre a file is uploaded

if upload_file is not None:
    st.success('file uploaded  successfully')

    #step-5 reacd csv file
    df= pd.read_csv(upload_file)


    #step-6 display data
    st.subheader('Dataset')
    
    
    #step-7 display dataset information
    st.write('file name:',upload_file.name)
    st.write('total row:',df.shape[0])
    st.write('total columns:',df.shape[1])

    #step-8 display the missing values
    st.subheader('missing values:')
    st.write(df.isnull().sum())

    #step-9 display the statistiacl summary
    st.subheader('statistical summary:')
    st.write(df.describe())

    #step-10 display the first five row
    st.header('first five row')
    st.write(df.head())

    #step-11 display the last five row
    st.header('last five row')
    st.write(df.tail())

    #step-12display columns names
    st.write('column name:',df.columns.tolist())
