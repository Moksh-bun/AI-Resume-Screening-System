import streamlit as st
import pandas as pd

from resume_parser import extract_text_from_pdf
from skills_extractor import extract_skills
from job_matcher import calculate_similarity

st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄"
)

st.title("📄 AI-Based Resume Screening System")
st.write("Upload your resume to get job recommendations")

uploaded_file = st.file_uploader(
    "Upload Resume (PDF only)", type=["pdf"]
)

jobs_df = pd.read_csv("jobs.csv")

if uploaded_file:
    resume_text = extract_text_from_pdf(uploaded_file)

    st.subheader("Extracted Skills")
    st.write(extract_skills(resume_text))

    similarity_scores = calculate_similarity(
        resume_text,
        jobs_df["Job_Description"].tolist()
    )

    jobs_df["Match Score (%)"] = (
        similarity_scores * 100
    ).round(2)

    st.subheader("Job Recommendations")
    st.dataframe(
        jobs_df.sort_values(
            by="Match Score (%)",
            ascending=False
        )
    )
