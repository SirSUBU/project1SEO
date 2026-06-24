"""
potential workflow:
1. Create a student
2. Add courses
3. Find students by school/major/course
4. Add/save a match
5. Add/view study sessions

possible funcitons:
show_menu()
get_user_choice()
handle_add_student()
handle_view_all_students()
handle_add_course()
handle_find_students_by_school()
handle_find_students_by_major()
handle_find_students_by_course()
handle_add_match()
handle_save_match()
handle_view_saved_matches()
handle_add_study_session()
handle_view_study_sessions()
run_cli()
"""
def handle_add_student():
    """Generate input when adding one student into db"""
    name = input("Name: ")
    school = input("School: ")
    major = input("Major: ")
    study_style = input("Study style: ")
    calendar_email = input("Calendar email: ")

    result = databases.add_student(name, school, major, study_style, calendar_email)
    print(result)
