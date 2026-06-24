from groq import Groq
from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()

# Initialize Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def explain_match(job_text, resume_text):
    """
    Uses an LLM to generate a short explanation of why a resume matches
    a given job description.
    """

    prompt = f"""
You are an AI hiring assistant.

Analyze the job description and candidate resume.

Return ONLY 5 short bullet points explaining the candidate-job match.

STRICT RULES:
- DO NOT write any introduction
- DO NOT write headings
- DO NOT write explanations
- ONLY return bullet points
- Each bullet must be one line
- Maximum 5 bullets

Example Output:

• Strong Python and SQL skills match job requirements
• Good experience with machine learning models
• Familiar with data visualization tools like Power BI
• Missing cloud technologies like AWS or Docker
• Overall a strong candidate for interview

JOB DESCRIPTION:
{job_text[:1200]}

RESUME:
{resume_text[:1200]}
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=120,
            temperature=0.2
        )

        return response.choices[0].message.content.strip()

    except Exception as e:
        return f"AI reasoning unavailable: {str(e)}"