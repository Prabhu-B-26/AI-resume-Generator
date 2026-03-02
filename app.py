import streamlit as st
from resume_generator import generate_resume_text
from pdf_generator import html_to_pdf

st.set_page_config(page_title="AI Resume Generator")
st.title("AI Resume Generator")

name = st.text_input("Name")
email = st.text_input("Email")
phone = st.text_input("Phone")
education = st.text_area("Education")
work_exp = st.text_area("Work Experience")
projects = st.text_area("Projects")
certifications = st.text_area("Certifications")
skills = st.text_input("Skills")
languages = st.text_input("Languages Known")

if st.button("Generate Resume"):
    if not (name and email and phone and education and skills):
        st.error("Name, Email, Phone, Education, and Skills are required.")
    else:
        data = {
            "name": name,
            "email": email,
            "phone": phone,
            "education": education,
            "work_exp": work_exp,
            "projects": projects,
            "certifications": certifications,
            "skills": skills,
            "languages": languages,
        }


        html = generate_resume_text(data)
        with open("templates/resume.html","w",encoding="utf-8") as f:
            f.write(html)

        html_to_pdf("templates/resume.html","resume.pdf")
        with open("resume.pdf","rb") as f:
            st.download_button("📄 Download PDF",f,"resume.pdf","application/pdf")
