
import streamlit as st
import re
from pypdf import PdfReader
from io import BytesIO

# Page configuration
st.set_page_config(
    page_title="AI Resume Screening",
    page_icon="📄",
    layout="wide"
)

# Custom design
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
h1 {
    color: #243b64;
}
</style>
""", unsafe_allow_html=True)

# Title
st.title("🤖 AI Resume Screening System")
st.write("Smart Resume Analysis & Job Skill Matching")

st.divider()

# Sidebar
st.sidebar.title("📌 Navigation")
st.sidebar.info("Upload a resume and compare it with job requirements.")
st.sidebar.write("**Project:** AI Resume Screening")
st.sidebar.write("**Technology:** Python, Streamlit")

# Skills database
skills_list = [
    "Python", "Java", "C", "C++", "SQL",
    "HTML", "CSS", "JavaScript",
    "Machine Learning", "Deep Learning",
    "Data Science", "Pandas", "NumPy",
    "TensorFlow", "Scikit-learn",
    "Power BI", "Tableau", "Git",
    "GitHub", "AWS"
]

# PDF extraction
def extract_resume_text(file):
    reader = PdfReader(BytesIO(file.read()))
    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text

# Skill extraction
def extract_skills(text):
    found = []

    for skill in skills_list:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text, re.IGNORECASE):
            found.append(skill)

    return found


# Main section
st.header("📂 Upload Resume")

uploaded_file = st.file_uploader(
    "Choose candidate resume (PDF)",
    type=["pdf"]
)

st.header("💼 Job Requirements")

job_description = st.text_area(
    "Enter job description",
    placeholder="Enter required skills and job details...",
    height=150
)

# Analysis
if st.button("🚀 Analyse Resume", type="primary"):

    if uploaded_file is None:
        st.warning("Please upload a resume.")

    elif not job_description.strip():
        st.warning("Please enter a job description.")

    else:
        try:
            resume_text = extract_resume_text(uploaded_file)

            resume_skills = extract_skills(resume_text)
            required_skills = extract_skills(job_description)

            matched = [
                skill for skill in required_skills
                if skill in resume_skills
            ]

            missing = [
                skill for skill in required_skills
                if skill not in resume_skills
            ]

            st.divider()
            st.header("📊 Resume Analysis Dashboard")

            if not required_skills:
                st.warning("No recognised skills found in the job description.")

            else:
                score = (
                    len(matched) / len(required_skills)
                ) * 100

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Skill Match",
                    f"{score:.1f}%"
                )

                col2.metric(
                    "Matched Skills",
                    len(matched)
                )

                col3.metric(
                    "Missing Skills",
                    len(missing)
                )

                st.subheader("Skill Matching Progress")
                st.progress(score / 100)

                left, right = st.columns(2)

                with left:
                    st.subheader("✅ Matched Skills")

                    if matched:
                        for skill in matched:
                            st.success(skill)
                    else:
                        st.info("No matching skills found.")

                with right:
                    st.subheader("❌ Missing Skills")

                    if missing:
                        for skill in missing:
                            st.warning(skill)
                    else:
                        st.success("No missing skills!")

                with st.expander("View extracted resume text"):
                    st.text(resume_text)

                st.caption(
                    "This tool measures skill overlap only. "
                    "It should support human review, not make hiring decisions."
                )

        except Exception as e:
            st.error(f"Error processing resume: {e}")

# Footer
st.divider()
st.caption("AI Resume Screening System | Developed using Python")
