# Name: JENELLE M. SABAL
# Section: IV-BSIT C
# Activity: P5 - Student Information File System
# Date: November 20, 2026

FILENAME = "students.txt"


def load_students():
    "Load student records from the text file."
    students = []

    try:
        with open(FILENAME, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()

                if line:
                    parts = line.split("|")

                    if len(parts) == 4:
                        try:
                            student = {
                                "id": parts[0],
                                "name": parts[1],
                                "section": parts[2],
                                "average": float(parts[3])
                            }
                            students.append(student)
                        except ValueError:
                            print(f"Warning: Skipping invalid record: {line}")

    except FileNotFoundError:
        # Start with an empty list if the file does not exist yet
        print("No existing student file found. Starting with an empty record list.")

    return students


def save_students(students):
    """Save all student records to the text file."""
    with open(FILENAME, "w", encoding="utf-8") as file:
        for student in students:
            line = (
                f"{student['id']}|{student['name']}|"
                f"{student['section']}|{student['average']}\n"
            )
            file.write(line)


def find_student_by_id(students, student_id):
    """Find and return a student using their ID."""
    for student in students:
        if student["id"] == student_id:
            return student

    return None


def get_valid_average():
    """Ask for a valid general average from 0 to 100."""
    while True:
        try:
            average = float(input("Enter general average (0-100): "))

            if 0 <= average <= 100:
                return average

            print("Invalid average! Enter a value from 0 to 100.")

        except ValueError:
            print("Invalid input! Please enter a numeric average.")


def add_student(students):
    """Add a new student record."""
    print("\n========== ADD STUDENT ==========")

    student_id = input("Enter student ID: ").strip()

    if not student_id:
        print("Student ID cannot be empty.")
        return

    if find_student_by_id(students, student_id):
        print("A student with that ID already exists.")
        return

    name = input("Enter full name: ").strip()
    section = input("Enter course/section: ").strip()

    if not name or not section:
        print("Name and course/section cannot be empty.")
        return

    # The | character is used to separate fields in the text file
    if "|" in student_id or "|" in name or "|" in section:
        print("The | character is not allowed in student information.")
        return

    average = get_valid_average()

    student = {
        "id": student_id,
        "name": name,
        "section": section,
        "average": average
    }

    students.append(student)
    save_students(students)

    print(f"\nStudent {name} has been added successfully!")


def display_students(students):
    """Display all student records."""
    print("\n========== ALL STUDENTS ==========")

    if not students:
        print("No student records found.")
        return

    for number, student in enumerate(students, start=1):
        print(f"\nStudent #{number}")
        print(f"Student ID: {student['id']}")
        print(f"Full Name: {student['name']}")
        print(f"Course/Section: {student['section']}")
        print(f"General Average: {student['average']:.2f}")

    print("\n----------------------------------")
    print(f"Total Students: {len(students)}")


def search_student(students):
    """Search for a student using their ID."""
    print("\n========== SEARCH STUDENT ==========")

    student_id = input("Enter student ID to search: ").strip()
    student = find_student_by_id(students, student_id)

    if student:
        print("\nStudent record found!")
        print(f"Student ID: {student['id']}")
        print(f"Full Name: {student['name']}")
        print(f"Course/Section: {student['section']}")
        print(f"General Average: {student['average']:.2f}")
    else:
        print("Student ID not found.")


def update_student(students):
    """Update an existing student's information."""
    print("\n========== UPDATE STUDENT ==========")

    student_id = input("Enter student ID to update: ").strip()
    student = find_student_by_id(students, student_id)

    if student is None:
        print("Student ID not found.")
        return

    print("\nCurrent Student Information:")
    print(f"Full Name: {student['name']}")
    print(f"Course/Section: {student['section']}")
    print(f"General Average: {student['average']:.2f}")

    print("\nEnter the new information.")

    new_name = input("Enter new full name: ").strip()
    new_section = input("Enter new course/section: ").strip()

    if not new_name or not new_section:
        print("Name and course/section cannot be empty.")
        return

    if "|" in new_name or "|" in new_section:
        print("The | character is not allowed in student information.")
        return

    new_average = get_valid_average()

    student["name"] = new_name
    student["section"] = new_section
    student["average"] = new_average

    save_students(students)

    print("\nStudent information updated successfully!")


def display_menu():
    """Display the main menu."""
    print("\n========== STUDENT INFORMATION SYSTEM ==========")
    print("[1] Add Student")
    print("[2] Display All Students")
    print("[3] Search Student by ID")
    print("[4] Update Student Information")
    print("[5] Exit")
    print("================================================")


def main():
    # Load saved records when the program starts
    students = load_students()

    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student(students)

        elif choice == "2":
            display_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            update_student(students)

        elif choice == "5":
            print("\nThank you for using the Student Information System!")
            print("Program ended.")
            break

        else:
            print("\nInvalid choice! Please select from 1 to 5.")


if __name__ == "__main__":
    main()
