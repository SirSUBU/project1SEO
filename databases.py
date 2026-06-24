from pathlib import Path

import pandas as pd
import sqlalchemy as db

# instead of using get(), setup own db instance
DATABASE_NAME = "studymatch.db"
DATABASE_URL = f"sqlite:///{DATABASE_NAME}"

engine = db.create_engine(DATABASE_URL)
metadata = db.MetaData()

# for generating, use Table() function
# also includes value params
students = db.Table(
    "students",
    metadata,
    db.Column("id", db.Integer, primary_key=True),
    db.Column("name", db.String, nullable=False),
    db.Column("school", db.String, nullable=False),
    db.Column("major", db.String, nullable=False),
    db.Column("study_style", db.String),
    db.Column("calendar_email", db.String),
)

# for F-Key, use .ForeignKey() with table.*value_name* as input
courses = db.Table(
    "courses",
    metadata,
    db.Column("id", db.Integer, primary_key=True),
    db.Column("student_id", db.Integer, db.ForeignKey("students.id")),
    db.Column("course_name", db.String, nullable=False),
)

matches = db.Table(
    "matches",
    metadata,
    db.Column("id", db.Integer, primary_key=True),
    db.Column("student_id", db.Integer, db.ForeignKey("students.id")),
    db.Column("matched_student_id", db.Integer, db.ForeignKey("students.id")),
    db.Column("match_score", db.Integer, nullable=False),
    db.Column("saved", db.Boolean, default=False),
)

study_sessions = db.Table(
    "study_sessions",
    metadata,
    db.Column("id", db.Integer, primary_key=True),
    db.Column("student_id", db.Integer, db.ForeignKey("students.id")),
    db.Column("matched_student_id", db.Integer, db.ForeignKey("students.id")),
    db.Column("suggested_time", db.String, nullable=False),
    db.Column("topic", db.String),
)


def create_database() -> None:
    """Create all tables."""
    metadata.create_all(engine)


# NOTE: reset_database() deletes all table data, only use for testing/demo
def reset_database() -> None:
    """Drop and recreate all tables for testing/demo setup."""
    metadata.drop_all(engine)
    metadata.create_all(engine)


def database_exists() -> bool:
    """Check whether the SQLite database file exists."""
    return Path(DATABASE_NAME).exists()


# NOTE: for return that are not into DataFrame, return updated table that function originates from
def add_student(name, school, major, study_style=None, calendar_email=None):
    """Add one student."""
    with engine.connect() as connection:
        query = db.text("""
        INSERT INTO students (name, school, major, study_style, calendar_email)
        VALUES (:name, :school, :major, :study_style, :calendar_email);
        """)
        connection.execute(query, {"name": name, "school": school, "major": major, "study_style": study_style, "calendar_email": calendar_email})
        connection.commit()

    return get_all_students()


def get_student(student_id):
    """Query one student by ID."""
    with engine.connect() as connection:
        query = db.text("""
        SELECT * FROM students
        WHERE id = :student_id;
        """)
        result = connection.execute(query, {"student_id": student_id}).fetchall()

    return pd.DataFrame(result)


def get_all_students():
    """Query all students."""
    with engine.connect() as connection:
        query = db.text("""
        SELECT * FROM students;
        """)
        # does not use a placeholder, no dict needs to pass
        result = connection.execute(query).fetchall()

    return pd.DataFrame(result)


def update_student(student_id, school=None, major=None, study_style=None):
    """Update one student."""
    with engine.connect() as connection:
        query = db.text("""
        UPDATE students
        SET school = COALESCE(:school, school),
        major = COALESCE(:major, major),
        study_style = COALESCE(:study_style, study_style)
        WHERE id = :student_id;
        """)
        # recall coalesce: replace null with first non null
        connection.execute(query, {"school": school, "major": major, "study_style": study_style, "student_id": student_id})
        # update query so no return rather commit to db
        connection.commit()

    # testing: return back table to see what changed
    return get_student(student_id)


def add_course(student_id, course_name):
    """Add a course for one student."""
    with engine.connect() as connection:
        query = db.text("""
        INSERT INTO courses (student_id, course_name)
        VALUES (:student_id, :course_name);
        """)
        connection.execute(query, {"student_id": student_id, "course_name": course_name})
        connection.commit()

    return get_student_courses(student_id)


def get_student_courses(student_id):
    """Query courses for one student."""
    with engine.connect() as connection:
        query = db.text("""
        SELECT * FROM courses
        WHERE student_id = :student_id;
        """)
        result = connection.execute(query, {"student_id": student_id}).fetchall()

    return pd.DataFrame(result)


def find_students_by_school(school):
    """Query students by school."""
    with engine.connect() as connection:
        query = db.text("""
        SELECT * FROM students
        WHERE school = :school;
        """)
        result = connection.execute(query, {"school": school}).fetchall()

    return pd.DataFrame(result)


def find_students_by_major(major):
    """Query students by major."""
    with engine.connect() as connection:
        query = db.text("""
        SELECT * FROM students
        WHERE major = :major;
        """)
        result = connection.execute(query, {"major": major}).fetchall()

    return pd.DataFrame(result)


def find_students_by_course(course_name):
    """Query students by course name."""
    with engine.connect() as connection:
        query = db.text("""
        SELECT students.*
        FROM students
        JOIN courses ON students.id = courses.student_id
        WHERE courses.course_name = :course_name;
        """)
        result = connection.execute(query, {"course_name": course_name}).fetchall()

    return pd.DataFrame(result)


def add_match(student_id, matched_student_id, match_score, saved=False):
    """Add a match between two students."""
    with engine.connect() as connection:
        query = db.text("""
        INSERT INTO matches (student_id, matched_student_id, match_score, saved)
        VALUES (:student_id, :matched_student_id, :match_score, :saved);
        """)
        connection.execute(query, {"student_id": student_id, "matched_student_id": matched_student_id, "match_score": match_score, "saved": saved})
        connection.commit()

    # NOTE: this returns the full matches table because saved=False would not show in get_saved_matches
    return table_to_dataframe("matches")


def save_match(match_id):
    """Mark a match as saved."""
    with engine.connect() as connection:
        query = db.text("""
        UPDATE matches
        SET saved = True
        WHERE id = :match_id;
        """)
        connection.execute(query, {"match_id": match_id})
        connection.commit()

    # in this case get the entire matches table
    return table_to_dataframe("matches")


def get_saved_matches(student_id):
    """Query saved matches for one student."""
    with engine.connect() as connection:
        query = db.text("""
        SELECT * FROM matches
        WHERE (student_id = :student_id OR matched_student_id = :student_id)
        AND saved = True;
        """)
        result = connection.execute(query, {"student_id": student_id}).fetchall()

    return pd.DataFrame(result)


def add_study_session(student_id, matched_student_id, suggested_time, topic=None):
    """Add a study session."""
    with engine.connect() as connection:
        query = db.text("""
        INSERT INTO study_sessions (student_id, matched_student_id, suggested_time, topic)
        VALUES (:student_id, :matched_student_id, :suggested_time, :topic);
        """)
        connection.execute(query, {"student_id": student_id, "matched_student_id": matched_student_id, "suggested_time": suggested_time, "topic": topic})
        connection.commit()

    return get_study_sessions(student_id)


def get_study_sessions(student_id):
    """Query study sessions for one student."""
    with engine.connect() as connection:
        query = db.text("""
        SELECT * FROM study_sessions
        WHERE student_id = :student_id
        OR matched_student_id = :student_id;
        """)
        # NOTE: returns sessions where the student is either person in the study session
        result = connection.execute(query, {"student_id": student_id}).fetchall()

    return pd.DataFrame(result)


def table_to_dataframe(table_name):
    """Read a table into a pandas DataFrame."""
    with engine.connect() as connection:
        # NOTE: only use table_to_dataframe with table names we wrote, not user input
        query = db.text(f"SELECT * FROM {table_name};")
        results = connection.execute(query).fetchall()

    return pd.DataFrame(results)


if __name__ == "__main__":
    create_database()
    print(f"Database ready: {DATABASE_NAME}")