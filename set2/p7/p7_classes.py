# Name: JENELLE M. SABAL
# Section: IV-BSIT C
# Activity: P7 - Student Management System with Classes
# Date: November 20, 2026


# STUDENT CLASS
class Student:
    def __init__(self, student_id, name, course, grade):
        self.student_id = student_id
        self.name = name
        self.course = course

        # Private attribute
        self.__grade = 0

        # Set the initial grade using the validation method
        self.set_grade(grade)

    # Method to display student information
    def display_info(self):
        print(f"Student ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Course: {self.course}")
        print(f"Grade: {self.__grade:.2f}")

    # Method to read the private grade
    def get_grade(self):
        return self.__grade

    # Method to update the private grade with validation
    def set_grade(self, new_grade):
        if 0 <= new_grade <= 100:
            self.__grade = new_grade
            return True
        else:
            print("Invalid grade! Grade must be from 0 to 100.")
            return False

    # Method to update student information
    def update_info(self, new_name, new_course):
        self.name = new_name
        self.course = new_course
        print(f"Information for {self.name} has been updated!")


# SUBJECT CLASS
class Subject:
    def __init__(self, subject_code, subject_name):
        self.subject_code = subject_code
        self.subject_name = subject_name

    def display_subject(self):
        print(f"{self.subject_code} - {self.subject_name}")


# SECTION CLASS
class Section:
    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []
        self.subjects = []

    # Add a student object to the section
    def add_student(self, student):
        self.students.append(student)

    # Add a subject object to the section
    def add_subject(self, subject):
        self.subjects.append(subject)

    # Display all students in the section
    def display_students(self):
        print("\n========== STUDENT LIST ==========")
        print(f"Section: {self.section_name}")
        print(f"Total Students: {len(self.students)}")
        print("==================================")

        for number, student in enumerate(self.students, start=1):
            print(f"\nStudent #{number}")
            student.display_info()

    # Display all subjects in the section
    def display_subjects(self):
        print("\n========== SUBJECTS ==========")

        for subject in self.subjects:
            subject.display_subject()


# MAIN PROGRAM
def main():
    print("======================================")
    print("   STUDENT MANAGEMENT SYSTEM")
    print("   Section: IV-BSIT C")
    print("======================================")

    # Create three student objects
    student1 = Student("2026001", "Juan Cruz", "BSIT", 88)
    student2 = Student("2026002", "Maria Santos", "BSIT", 92)
    student3 = Student("2026003", "Pedro Reyes", "BSIT", 85)

    # Create subject objects
    subject1 = Subject("ELEC4", "Python Programming")
    subject2 = Subject("ELEC3", "Node.js Programming")

    # Create a section object
    section = Section("IV-BSIT C")

    # Add students to the section
    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    # Add subjects to the section
    section.add_subject(subject1)
    section.add_subject(subject2)

    # Display the original student information
    print("\n--- ORIGINAL STUDENT RECORDS ---")
    section.display_students()

    # Update one student's information
    print("\n--- UPDATING STUDENT INFORMATION ---")
    student2.update_info("Maria Santos", "BSIT - Updated")
    student2.set_grade(95)

    # Demonstrate invalid grade handling
    print("\n--- TESTING GRADE VALIDATION ---")
    student2.set_grade(150)

    # Display the updated student records
    print("\n--- UPDATED STUDENT RECORDS ---")
    section.display_students()

    # Display the subjects
    section.display_subjects()

    print("\nStudent Management System completed.")


if __name__ == "__main__":
    main()
