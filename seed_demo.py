import databases


def seed_demo_data():
    """Reset and populate the database with demo data."""
    databases.reset_database()

    databases.add_student(
        "Maya",
        "UIC",
        "Computer Science",
        "quiet review",
        "maya@example.com",
    )
    databases.add_student(
        "Jordan",
        "UIC",
        "Computer Science",
        "group practice",
        "jordan@example.com",
    )
    databases.add_student(
        "Sam",
        "UIC",
        "Data Science",
        "quiet review",
        "sam@example.com",
    )
    databases.add_student(
        "Avery",
        "DePaul",
        "Biology",
        "flashcards",
        "avery@example.com",
    )

    databases.add_course(1, "Intro to Computer Science")
    databases.add_course(1, "Calculus I")
    databases.add_course(2, "Intro to Computer Science")
    databases.add_course(2, "English Composition")
    databases.add_course(3, "Intro to Computer Science")
    databases.add_course(3, "Data Analytics")
    databases.add_course(4, "Biology I")

    databases.add_match(1, 2, 8, True)
    databases.add_match(1, 3, 6, False)

    databases.add_study_session(
        1,
        2,
        "Thursday 5 PM",
        "Review Python functions",
    )


def show_demo_tables():
    """Print demo tables for quick checking."""
    print("\nStudents")
    print(databases.get_all_students())

    print("\nCourses for student 1")
    print(databases.get_student_courses(1))

    print("\nStudents in Intro to Computer Science")
    print(databases.find_students_by_course("Intro to Computer Science"))

    print("\nSaved matches for student 1")
    print(databases.get_saved_matches(1))

    print("\nStudy sessions for student 1")
    print(databases.get_study_sessions(1))


if __name__ == "__main__":
    seed_demo_data()
    show_demo_tables()
