from genai import generate_study_invite
from genai import generate_study_plan

def test_invite():
  result = generate_study_invite(
    "Tsion",
    "CSS 142",
    "Friday at 2"
  )

  assert len(result) > 0

def test_plan():
  result = generate_study_plan("CSS 142")

  assert len(result) > 0