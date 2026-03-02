import os
import requests
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

def generate_resume_text(resume_data):
    prompt = f"""
You are a professional resume builder and career coach.

Using the following input details, do TWO things:

1. **Generate a modern, professional resume** in **well-formatted HTML**. 
   - Use clear sections: Name, Contact, Education, Projects, Skills.
   - Keep it clean, minimalist, and professional.
   - Use basic inline CSS for layout and fonts.
   - Make sure it is visually appealing and readable.

2. **Analyze the resume content critically** and at the **end of the HTML**, provide a `<section>` titled **"AI Feedback & Suggestions"** containing:
   - A **bullet list** of what’s good about the resume.
   - A **bullet list** of areas to improve (e.g., missing technical skills, vague project descriptions, no achievements, etc.).
   - Recommend any **extra sections** to add (like internships, certifications, accomplishments).
   - Suggest how the candidate can **enhance their resume for job readiness**.

3. Use left-aligned content only. Avoid flex/grid. Use <div> and <ul> structures only. Add consistent spacing between sections.
   

Here is the resume input data:
    Name: {resume_data.get('name', '')}
    Email: {resume_data.get('email', '')}
    Phone: {resume_data.get('phone', '')}
    Education: {resume_data.get('education', '')}
    Work Experience: {resume_data.get('work_exp', '')}
    Projects: {resume_data.get('projects', '')}
    Certifications: {resume_data.get('certifications', '')}
    Skills: {resume_data.get('skills', '')}
    Languages: {resume_data.get('languages', '')}

"""



    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "HTTP-Referer": "http://localhost",
        "X-Title": "Resume Generator"
    }

    data = {
    "model": "openai/gpt-3.5-turbo", 
    "max_tokens": 600, 
    "messages": [
        {"role": "user", "content": prompt}
    ]
}

    response = requests.post("https://openrouter.ai/api/v1/chat/completions", headers=headers, json=data)

    if response.status_code == 200:
         result = response.json()["choices"][0]["message"]["content"]

    # Ensure full HTML gets closed (Gemini sometimes cuts off early)
         if not result.strip().endswith("</html>"):
             result += "\n</html>"

         return result
    else:
         raise Exception(f"OpenRouter error: {response.status_code} - {response.text}")

