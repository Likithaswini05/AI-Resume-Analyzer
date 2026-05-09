import streamlit as st
import PyPDF2
from skills import skills_list

st.title("AI Resume Analyzer")

uploaded_file = st.file_uploader("Upload Resume", type="pdf")

job_description = st.text_area("Paste Job Description")

def extract_text(pdf_file):
    text = ""
    reader = PyPDF2.PdfReader(pdf_file)

    for page in reader.pages:
        text += page.extract_text()

    return text.lower()

if uploaded_file is not None:

    resume_text = extract_text(uploaded_file)

    matched_skills = []

    for skill in skills_list:
        if skill.lower() in resume_text:
            matched_skills.append(skill)

    score = 0

    if job_description:
        jd_words = job_description.lower().split()

        matched_words = 0

        for word in jd_words:
            if word in resume_text:
                matched_words += 1

        score = int((matched_words / len(jd_words)) * 100)

    st.subheader("Detected Skills")
    st.write(matched_skills)

    st.subheader("ATS Score")
    st.progress(score)
    st.write(f"{score}% Match")

    missing_skills = []

    for skill in skills_list:
        if skill.lower() in job_description.lower() and skill.lower() not in resume_text:
            missing_skills.append(skill)

    st.subheader("Missing Skills")
    st.write(missing_skills)