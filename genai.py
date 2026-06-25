import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
  api_key=os.getenv("GEMINI_API_KEY")
)

def generate_study_invite(name, course, time):
  return (
    f"Hello {name}, we're both in {course} and free {time}."
    f" Want to meet up and study together?"
  )

def generate_study_plan(course):
  return (
    f"Study Plan for{course}: \n"
    "1. Review notes\n"
    "2. Complete practice problems\n"
    "3. Quiz yourself on the concepts"
  )

def generate_ai_study_invite(name, course, time):
  prompt = f"""
  Write a study initation for {name}.
  Course: {course}
  Time: {time}
  Keep it under 55 words.
  """
  
  response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
  )

  return response.text

def generate_ai_study_plan(course):
  prompt = f"""
Write a study plan for {course}.

Requirements: 
- Use 4 numbered steps.
- Put each step in its own line.
- Dont use bold text or markdowns or *
- Keep it under 80 words
"""
  response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
  )

  return response.text