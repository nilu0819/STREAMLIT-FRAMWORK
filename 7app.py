#step-1 importing a liberary

import streamlit as st

#step-2 create application title
st.title('file upload applicaiton')

#step-3 create file uploader
upload_file=st.file_uploader(
    "upload you file",
    type=['pdf','txt','csv']
)

# step-4 check whether a file is uploaded

if upload_file is not None:

    # display success message
    st.success('file uploaded successfully')

    #display file information
    st.write('file name:',upload_file.name)
    st.write('file type:',upload_file.type)
    st.write('file size:',upload_file.size)