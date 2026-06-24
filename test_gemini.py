from genai import generate_ai_study_invite, generate_ai_study_plan

print(
  generate_ai_study_invite(
    "Tsion",
    "CSS 142",
    "Friday at 2"
  )
)

print("\nStudy Plan: \n")
print(generate_ai_study_plan("CSS 142"))