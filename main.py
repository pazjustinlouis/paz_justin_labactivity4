from student_manager import StudentManager


def display_students(manager):
    students = manager.get_students()

    if not students:
        print("No students found.")
        return

    print("\nStudent List:")
    for student in students:
        print(
            f"ID: {student['id']} | "
            f"Name: {student['name']} | "
            f"Year Level: {student['year_level']}"
        )


def main():
    manager = StudentManager()

    manager.add_student({
        "id": "2026-001",
        "name": "Justin Louis P. Paz",
        "year_level": 2
    })

    manager.add_student({
        "id": "2026-002",
        "name": "Jaizel Briones",
        "year_level": 2
    })

    print("Student Management System")
    print("=========================")

    display_students(manager)

    print("\nSearching for student 2026-001:")
    student = manager.find_student("2026-001")

    if student:
        print(
            f"Found: {student['name']} "
            f"(Year Level: {student['year_level']})"
        )
    else:
        print("Student not found.")

    print("\nRemoving student 2026-002:")
    if manager.remove_student("2026-002"):
        print("Student removed successfully.")
    else:
        print("Student not found.")

    display_students(manager)


if __name__ == "__main__":
    main()