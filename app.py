import streamlit as st
from utils.extract import extract_text
from utils.skills import extract_skills, missing_skills
from utils.scoring import ats_score
from models.model_loader import load_model

# Load Transformer model once
model = load_model()

st.set_page_config(page_title="AI Multi-Resume Screening", layout="wide")
st.title("📂 AI Multi-Resume Screening System")
st.write("Upload multiple resumes and a job description to get ATS scores.")

# Multiple file uploader
uploaded_resumes = st.file_uploader("Upload Resumes", type=["pdf", "docx"], accept_multiple_files=True)
job_desc = st.text_area("Paste Job Description Here")
generate = st.button('Generate Ats')

results = []
if uploaded_resumes and job_desc:
    for resume_file in uploaded_resumes:
        resume_text = extract_text(resume_file)
        if not resume_text:
            continue

        score = ats_score(model, resume_text, job_desc)
        matched = extract_skills(resume_text)
        missing = missing_skills(resume_text)

        results.append({
            "file_name": resume_file.name,
            "score": score,
            "matched": matched,
            "missing": missing
        })

    # Show results in table format
    if generate:
        for res in results:
            st.subheader(f"📄 {res['file_name']}")
            st.metric("ATS Score", f"{res['score']}%")
            st.write("**Matched Skills:**", ", ".join(res['matched']) if res['matched'] else "None")
            st.write("**Missing Skills:**", ", ".join(res['missing']) if res['missing'] else "None")
            st.markdown("---")
