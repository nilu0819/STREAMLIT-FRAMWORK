# step 1 importing library
import streamlit as st

#step-2 create applicaiton title
st.title('text file reader')

# step-3 create file uploader
upload_file=st.file_uploader(
    'upload your text file',
    type=['txt']
)

#step-4 check whether a file ais uploaded

if upload_file is not None:
    st.success('file uploaded successfuly')

    #step-5 read file content
    content=upload_file.read().decode('utf-8')

    #step-6 display file content
    st.subheader('file content')
    st.write(content)
    