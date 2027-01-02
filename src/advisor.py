import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_advice(matching_skills, missing_skills, score):
    # Asks Groq for learning advice based on missing skills in resume.
    prompt = f"""
    A student is applying to software co-op roles, and scored {score}% on a job posting.
    They already have these skills: {matching_skills}.
    They are missing these skills: {missing_skills}.
    Give short, prioritized advice on which missing skill to learn first
    and how to start, building on what they already know.
    Keep it under 150 words. No code blocks.     
    """

    response = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        model="openai/gpt-oss-20b"
    )

    return response.choices[0].message.content