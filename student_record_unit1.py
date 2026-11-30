"""Student Record and Academic Management System - Unit 1 Prototype
Console-based program for basic student records, marks, attendance, and grades.
Run in VS Code: python student_record_unit1.py
"""

students = []


def read_mark(subject):
    """Read one subject mark in the inclusive range 0 to 100."""
    while True:
        try:
            mark = float(input(f"Enter marks for {subject} (0-100): ").strip())
        except ValueError:
            print("Invalid input. Enter a number between 0 and 100.")
            continue
        if 0 <= mark <= 100:
            return mark
        print("Marks must be between 0 and 100.")


def read_nonempty(prompt):
    """Read text until a non-empty value is supplied."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def calculate_average(marks):
    """Return the average of a list of subject marks."""
    return sum(marks) / len(marks) if marks else 0.0


def calculate_grade(average):
    """Convert the average percentage to a letter grade."""
    if average >= 90:
        return "A+"
    if average >= 80:
        return "A"
    if average >= 70:
        return "B"
    if average >= 60:
        return "C"
    if average >= 50:
        return "D"
    if average >= 35:
        return "E"
    return "F"


def find_student(roll_number):
    """Find a student by roll number, ignoring letter case."""
    target = roll_number.strip().casefold()
    for student in students:
        if student["roll_number"].casefold() == target:
            return student
    return None


def add_student():
    """Collect student information and add a new record to memory."""
    print("\n--- Add Student ---")
    roll = read_nonempty("Roll number: ")
    if find_student(roll):
        print("A student with that roll number already exists.")
        return

    name = read_nonempty("Student name: ")
    department = read_nonempty("Department: ")
    semester = read_nonempty("Semester: ")
    subject_count = 0
    while subject_count <= 0:
        try:
            subject_count = int(input("Number of subjects: ").strip())
            if subject_count <= 0:
                print("Enter at least one subject.")
        except ValueError:
            print("Enter a whole number for the subject count.")

    marks = []
    for number in range(1, subject_count + 1):
        subject = read_nonempty(f"Subject {number} name: ")
        marks.append({"subject": subject, "mark": read_mark(subject)})

    while True:
        try:
            attendance = float(input("Attendance percentage (0-100): ").strip())
        except ValueError:
            print("Enter attendance as a number from 0 to 100.")
            continue
        if 0 <= attendance <= 100:
            break
        print("Attendance must be between 0 and 100.")

    students.append({
        "roll_number": roll,
        "name": name,
        "department": department,
        "semester": semester,
        "marks": marks,
        "attendance": attendance,
    })
    print(f"Student {name} added successfully.")


def display_student(student):
    """Print one student's details, marks, average, and grade."""
    marks = student["marks"]
    average = calculate_average([item["mark"] for item in marks])
    print(f"\nRoll number : {student['roll_number']}")
    print(f"Name        : {student['name']}")
    print(f"Department  : {student['department']}")
    print(f"Semester    : {student['semester']}")
    print("Marks       : " + (", ".join(
        f"{item['subject']}: {item['mark']:g}" for item in marks
    ) or "None"))
    print(f"Average     : {average:.2f}%")
    print(f"Grade       : {calculate_grade(average)}")
    print(f"Attendance  : {student['attendance']:.2f}%")


def display_students():
    """Display a concise list of all student records."""
    print("\n--- Student Records ---")
    if not students:
        print("No student records available.")
        return
    print(f"{'Roll Number':<16}{'Name':<25}{'Department':<18}{'Semester':<12}{'Average':<10}{'Grade':<8}")
    print("-" * 89)
    for student in students:
        average = calculate_average([item["mark"] for item in student["marks"]])
        print(f"{student['roll_number']:<16}{student['name']:<25}"
              f"{student['department']:<18}{student['semester']:<12}"
              f"{average:>7.2f}%{'':<2}{calculate_grade(average):<8}")


def search_student():
    """Search for and display a record using its roll number."""
    roll = input("Enter roll number to search: ").strip()
    student = find_student(roll)
    if student:
        display_student(student)
    else:
        print("Student record not found.")


def display_menu():
    """Print the numbered application menu."""
    print("\n===== STUDENT RECORD AND ACADEMIC MANAGEMENT SYSTEM =====")
    print("1. Add student")
    print("2. Display all student records")
    print("3. Search student")
    print("4. Exit")


def main():
    """Run the menu loop until the user chooses to exit."""
    while True:
        display_menu()
        choice = input("Enter your choice (1-4): ").strip()
        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            print("Thank you. Goodbye!")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 4.")


if __name__ == "__main__":
    main()
