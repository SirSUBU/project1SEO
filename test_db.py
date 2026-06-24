import sqlalchemy as db

from databases import create_database, engine, get_student, get_all_students
from databases import update_student

#DISCLOSURE: USED AI TO GENERATE QUICK TEST FILE BASED ON SAUB CURRENT IMPLEMENTATIONS
from databases import reset_database

reset_database() #reset to every run instead of keeping instance

with engine.connect() as connection:
    query = db.text("""
    INSERT INTO students (name, school, major, study_style, calendar_email)
    VALUES (:name, :school, :major, :study_style, :calendar_email);
    """)

    connection.execute(query, {
        "name": "Alex",
        "school": "UIC",
        "major": "Biology",
        "study_style": "quiet",
        "calendar_email": "alex@example.com"
    })

    connection.commit()


print("Student before update:")
print(get_student(1))

update_student(1, major="Computer Science")

print("Student after update:")
print(get_student(1))

print("All students:")
print(get_all_students())