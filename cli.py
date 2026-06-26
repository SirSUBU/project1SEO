import databases


"""
potential workflow:
1. Create a student
2. Add courses
3. Find students by school/major/course
4. Add/save a match
5. Add/view study sessions
"""


def show_menu():
    """Show the main menu."""
    print("\nStudyMatch")
    print("1. Add student")
    print("2. View all students")
    print("3. Add course")
    print("4. Find students by school")
    print("5. Find students by major")
    print("6. Find students by course")
    print("7. Add match")
    print("8. Save match")
    print("9. View saved matches")
    print("10. Add study session")
    print("11. View study sessions")
    print("0. Exit")


def get_user_choice():
    """Get menu choice from user."""
    return input("Choose an option: ")


def handle_add_student():
    """Handle adding one student."""
    name = input("Name: ")
    school = input("School: ")
    major = input("Major: ")
    study_style = input("Study style: ")
    calendar_email = input("Calendar email: ")

    result = databases.add_student(name, school, major, study_style, calendar_email)
    print(result)


def handle_view_all_students():
    """Handle viewing all students."""
    result = databases.get_all_students()
    print(result)


def handle_add_course():
    """Handle adding one course."""
    student_id = int(input("Student ID: "))
    course_name = input("Course name: ")

    result = databases.add_course(student_id, course_name)
    print(result)


def handle_find_students_by_school():
    """Handle searching students by school."""
    school = input("School: ")

    result = databases.find_students_by_school(school)
    print(result)


def handle_find_students_by_major():
    """Handle searching students by major."""
    major = input("Major: ")

    result = databases.find_students_by_major(major)
    print(result)


def handle_find_students_by_course():
    """Handle searching students by course."""
    course_name = input("Course name: ")

    result = databases.find_students_by_course(course_name)
    print(result)


def handle_add_match():
    """Handle adding one match."""
    student_id = int(input("Student ID: "))
    matched_student_id = int(input("Matched student ID: "))
    match_score = int(input("Match score: "))
    saved_answer = input("Save match now? (yes/no): ")

    saved = saved_answer.lower() == "yes"

    result = databases.add_match(student_id, matched_student_id, match_score, saved)
    print(result)


def handle_save_match():
    """Handle saving one match."""
    match_id = int(input("Match ID: "))

    result = databases.save_match(match_id)
    print(result)


def handle_view_saved_matches():
    """Handle viewing saved matches."""
    student_id = int(input("Student ID: "))

    result = databases.get_saved_matches(student_id)
    print(result)


def handle_add_study_session():
    """Handle adding one study session."""
    student_id = int(input("Student ID: "))
    matched_student_id = int(input("Matched student ID: "))
    suggested_time = input("Suggested time: ")
    topic = input("Topic: ")

    result = databases.add_study_session(student_id, matched_student_id, suggested_time, topic)
    print(result)


def handle_view_study_sessions():
    """Handle viewing study sessions."""
    student_id = int(input("Student ID: "))

    result = databases.get_study_sessions(student_id)
    print(result)


def run_cli():
    """Run the StudyMatch CLI."""
    databases.create_database()

    while True:
        show_menu()
        choice = get_user_choice()

        if choice == "1":
            handle_add_student()
        elif choice == "2":
            handle_view_all_students()
        elif choice == "3":
            handle_add_course()
        elif choice == "4":
            handle_find_students_by_school()
        elif choice == "5":
            handle_find_students_by_major()
        elif choice == "6":
            handle_find_students_by_course()
        elif choice == "7":
            handle_add_match()
        elif choice == "8":
            handle_save_match()
        elif choice == "9":
            handle_view_saved_matches()
        elif choice == "10":
            handle_add_study_session()
        elif choice == "11":
            handle_view_study_sessions()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    run_cli()
    #maybe give an example input for formatting purposes