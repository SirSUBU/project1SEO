import calendar_api
import databases
import matching


"""
potential workflow:
1. Create a student
2. Add courses
3. Find students by school/major/course
4. Suggest matches
5. Add/save a match
6. Add/view study sessions
7. Check shared availability
8. Generate invite/study plan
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
    print("7. Suggest matches for a student")
    print("8. Add match")
    print("9. Save match")
    print("10. View saved matches")
    print("11. Add study session")
    print("12. View study sessions")
    print("13. Check shared availability")
    print("14. Generate study invite")
    print("15. Generate study plan")
    print("0. Exit")


def get_user_choice():
    """Get menu choice from user."""
    return input("Choose an option, example 1: ")


def get_student_profile(student_id):
    """Build one student profile for matching."""
    student_table = databases.get_student(student_id)

    if student_table.empty:
        return None

    student = student_table.iloc[0]
    course_table = databases.get_student_courses(student_id)

    if course_table.empty:
        courses = []
    else:
        courses = course_table["course_name"].tolist()

    return {
        "id": int(student["id"]),
        "name": student["name"],
        "school": student["school"],
        "major": student["major"],
        "study_style": student["study_style"],
        "courses": courses,
    }


def get_all_student_profiles():
    """Build all student profiles for matching."""
    student_table = databases.get_all_students()
    profiles = []

    if student_table.empty:
        return profiles

    for student in student_table.to_dict("records"):
        profile = get_student_profile(student["id"])
        if profile is not None:
            profiles.append(profile)

    return profiles


def handle_add_student():
    """Handle adding one student."""
    name = input("Name, example Maya: ")
    school = input("School, example UIC: ")
    major = input("Major, example Computer Science: ")
    study_style = input("Study style, example quiet review: ")
    calendar_email = input("Calendar email, example maya@example.com: ")

    result = databases.add_student(name, school, major, study_style, calendar_email)
    print(result)


def handle_view_all_students():
    """Handle viewing all students."""
    result = databases.get_all_students()
    print(result)


def handle_add_course():
    """Handle adding one course."""
    student_id = int(input("Student ID, example 1: "))
    course_name = input("Course name, example Intro to Computer Science: ")

    result = databases.add_course(student_id, course_name)
    print(result)


def handle_find_students_by_school():
    """Handle searching students by school."""
    school = input("School, example UIC: ")

    result = databases.find_students_by_school(school)
    print(result)


def handle_find_students_by_major():
    """Handle searching students by major."""
    major = input("Major, example Computer Science: ")

    result = databases.find_students_by_major(major)
    print(result)


def handle_find_students_by_course():
    """Handle searching students by course."""
    course_name = input("Course name, example Intro to Computer Science: ")

    result = databases.find_students_by_course(course_name)
    print(result)


def handle_suggest_matches():
    """Handle suggesting ranked matches for one student."""
    student_id = int(input("Student ID to match, example 1: "))
    target = get_student_profile(student_id)

    if target is None:
        print("No student found with that ID.")
        return

    matches = []

    for profile in get_all_student_profiles():
        if profile["id"] == target["id"]:
            continue

        score = matching.scoring(target, profile)
        matches.append({
            "student_id": profile["id"],
            "name": profile["name"],
            "school": profile["school"],
            "major": profile["major"],
            "score": score,
        })

    matches.sort(key=lambda match: match["score"], reverse=True)

    if len(matches) == 0:
        print("No possible matches found yet.")
    else:
        import pandas as pd

        print(pd.DataFrame(matches))


def handle_add_match():
    """Handle adding one match."""
    student_id = int(input("Student ID, example 1: "))
    matched_student_id = int(input("Matched student ID, example 2: "))
    match_score = int(input("Match score, example 8: "))
    saved_answer = input("Save match now? Type yes or no, example yes: ")

    saved = saved_answer.lower() == "yes"

    result = databases.add_match(student_id, matched_student_id, match_score, saved)
    print(result)


def handle_save_match():
    """Handle saving one match."""
    match_id = int(input("Match ID, example 1: "))

    result = databases.save_match(match_id)
    print(result)


def handle_view_saved_matches():
    """Handle viewing saved matches."""
    student_id = int(input("Student ID, example 1: "))

    result = databases.get_saved_matches(student_id)
    print(result)


def handle_add_study_session():
    """Handle adding one study session."""
    student_id = int(input("Student ID, example 1: "))
    matched_student_id = int(input("Matched student ID, example 2: "))
    suggested_time = input("Suggested time, example Thursday 5 PM: ")
    topic = input("Topic, example Review Python functions: ")

    result = databases.add_study_session(student_id, matched_student_id, suggested_time, topic)
    print(result)


def handle_view_study_sessions():
    """Handle viewing study sessions."""
    student_id = int(input("Student ID, example 1: "))

    result = databases.get_study_sessions(student_id)
    print(result)


def handle_check_shared_availability():
    """Handle checking shared open times."""
    first_slots = input("First student free times, example Mon-6pm,Tue-7pm: ")
    second_slots = input("Second student free times, example Tue-7pm,Wed-5pm: ")

    first_list = [slot.strip() for slot in first_slots.split(",")]
    second_list = [slot.strip() for slot in second_slots.split(",")]
    shared_slots = calendar_api.overlapping_slots(first_list, second_list)

    print("Shared availability:")
    print(sorted(shared_slots))


def handle_generate_study_invite():
    """Handle generating a study invite."""
    name = input("Matched student name, example Jordan: ")
    course = input("Course name, example Intro to Computer Science: ")
    time = input("Study time, example Thursday 5 PM: ")
    ai_answer = input("Use Gemini if available? Type yes or no, example no: ")

    if ai_answer.lower() == "yes":
        import genai

        result = genai.generate_ai_study_invite(name, course, time)
    else:
        import genai

        result = genai.generate_study_invite(name, course, time)

    print(result)


def handle_generate_study_plan():
    """Handle generating a study plan."""
    course = input("Course name, example Intro to Computer Science: ")
    ai_answer = input("Use Gemini if available? Type yes or no, example no: ")

    if ai_answer.lower() == "yes":
        import genai

        result = genai.generate_ai_study_plan(course)
    else:
        import genai

        result = genai.generate_study_plan(course)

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
            handle_suggest_matches()
        elif choice == "8":
            handle_add_match()
        elif choice == "9":
            handle_save_match()
        elif choice == "10":
            handle_view_saved_matches()
        elif choice == "11":
            handle_add_study_session()
        elif choice == "12":
            handle_view_study_sessions()
        elif choice == "13":
            handle_check_shared_availability()
        elif choice == "14":
            handle_generate_study_invite()
        elif choice == "15":
            handle_generate_study_plan()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    run_cli()
