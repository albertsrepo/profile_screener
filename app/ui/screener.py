import streamlit as st
import requests

st.title("Profile Screener")

uploadedfile=st.file_uploader("Upload a profile in PDF format", type=["pdf"]   )

if uploadedfile is not None:
    st.write("File uploaded successfully!",uploadedfile.name)

    if st.button("Extract Information"):
        files = {'file': (uploadedfile.name, uploadedfile.getvalue(), 'application/pdf')}
        response = requests.post("http://localhost:8502/screenprofile/", files=files)

        if response.status_code == 200:
            st.subheader("Extracted Information:")
            st.text(response.text)
        else:
            st.error("Failed to extract information. Please try again.")