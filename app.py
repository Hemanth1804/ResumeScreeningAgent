import streamlit as st
from scoring import rank_resumes

st.title("🤖 Resume Screening Agent")
st.markdown("Rank resumes based on a job description using semantic similarity.")

# Job Description Input
job_description = st.text_area("📌 Paste Job Description")

# Resume upload
resumes = st.file_uploader(
    "📎 Upload Resumes (PDF / DOCX / TXT)",
    type=['pdf','docx','txt'],
    accept_multiple_files=True
)

# Rank button
if st.button("🚀 Rank Resumes"):
    if not job_description.strip():
        st.error("⚠ Please paste a job description.")
    elif not resumes:
        st.error("⚠ Please upload at least one resume.")
    else:
        ranked = rank_resumes(job_description, resumes)
        st.success("✅ Resumes ranked successfully!")

        # Display table
        st.table(ranked)

        # Show top result nicely
        st.markdown("### 🏆 Best Match")
        st.markdown(f"**{ranked[0]['filename']}** — {ranked[0]['match_score']}% match")
