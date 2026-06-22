import streamlit as st
from email_generator import generate_email
from vectorstore import create_db

st.title("AI Cold Email Generator")

job_desc = st.text_area("Paste Job Description")

if st.button("Generate Email"):
    if job_desc:
        db = create_db()
        results = db.similarity_search(job_desc, k=2)
        portfolio_context = "\n".join([r.page_content for r in results])
        email = generate_email(job_desc, portfolio_context)
        st.write(email)
    else:
        st.warning("Please fill job description")