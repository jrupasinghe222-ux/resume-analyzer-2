"""
Resume Analyzer Streamlit Application.

Provides a user interface for comparing a resume against
a job description using semantic similarity.
"""

import os
import tempfile

import streamlit as st

from app.predictor import calculate_similarity


# Configure the page
st.set_page_config(
    page_title="Resume Analyzer",
    page_icon="📄",
    layout="centered"
)

# Application title
st.title("📄 Resume Analyzer")

st.write(
    "Upload a resume and paste a job description to calculate "
    "their semantic similarity."
)

# Collect user input
uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

job_description = st.text_area(
    "Job Description",
    height=250,
    placeholder="Paste the job description here..."
)

# Run the analysis when the button is clicked

if st.button("Calculate Match"):

    # Validate user input
    if uploaded_file is None:
        st.error("Please upload a resume PDF.")
    elif not job_description.strip():
        st.error("Please enter a job description.")
    elif uploaded_file.type != "application/pdf":
        st.error("Please upload a PDF file.")
    else:
        temp_path = None

        try:
            # Save the uploaded PDF as a temporary file to get the file path
            with tempfile.NamedTemporaryFile(delete=False,suffix=".pdf") as temp_file:
                temp_file.write((uploaded_file.getbuffer()))
                temp_path = temp_file.name

            # Show a loading indicator while processing.
            with st.spinner("Calculating match score..."):
                similarity = calculate_similarity(temp_path, job_description)

            st.metric("Match Score",f"{similarity:.2%}")

        except:
            st.error("An unexpected error occurred while analyzing the resume.")

        finally:
            # Remove the temporary file after processing
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)