from pathlib import Path

import pandas as pd
import sqlalchemy as db


DATABASE_NAME = "studymatch.db"
DATABASE_URL = f"sqlite:///{DATABASE_NAME}"

engine = db.create_engine(DATABASE_URL)
metadata = db.MetaData()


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


def reset_database() -> None:
    """Drop and recreate all tables for testing/demo setup."""
    metadata.drop_all(engine)
    metadata.create_all(engine)


def database_exists() -> bool:
    """Check whether the SQLite database file exists."""
    return Path(DATABASE_NAME).exists()


def add_student(name, school, major, study_style=None, calendar_email=None):
    """Add one student."""


def get_student(student_id):
    """Query one student by ID."""


def get_all_students():
    """Query all students."""


def update_student(student_id, school=None, major=None, study_style=None):
    """Update one student."""


def add_course(student_id, course_name):
    """Add a course for one student."""


def get_student_courses(student_id):
    """Query courses for one student."""


def find_students_by_school(school):
    """Query students by school."""


def find_students_by_major(major):
    """Query students by major."""


def find_students_by_course(course_name):
    """Query students by course name."""


def add_match(student_id, matched_student_id, match_score, saved=False):
    """Add a match between two students."""


def save_match(match_id):
    """Mark a match as saved."""


def get_saved_matches(student_id):
    """Query saved matches for one student."""


def add_study_session(student_id, matched_student_id, suggested_time, topic=None):
    """Add a study session."""


def get_study_sessions(student_id):
    """Query study sessions for one student."""


def table_to_dataframe(table_name):
    """Read a table into a pandas DataFrame."""
    with engine.connect() as connection:
        query = db.text(f"SELECT * FROM {table_name};")
        results = connection.execute(query).fetchall()

    return pd.DataFrame(results)


if __name__ == "__main__":
    create_database()
    print(f"Database ready: {DATABASE_NAME}")
