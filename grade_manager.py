
# ==========================================
#       STUDENT GRADE MANAGER
# ==========================================

# Step 1: Store student records
students = []


# Step 2: Calculate student grade
def get_grade(mark):

    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# Step 3: Get student name
def get_student_name():

    while True:
        name = input("Enter student name: ").strip()

        if name == "":
            print("Error: Name cannot be empty.")

        elif not any(char.isalpha() for char in name):
            print("Error: Enter a valid name.")

        else:
            return name


# Step 4: Get student marks
def get_student_mark():

    while True:
        try:
            mark = int(input("Enter student mark (0-100): "))

            if mark < 0:
                print("Error: Marks cannot be negative.")

            elif mark > 100:
                print("Error: Marks cannot exceed 100.")

            else:
                return mark

        except ValueError:
            print("Error: Please enter a whole number.")


# Step 5: Add student
def add_student():

    print("\n--- ADD STUDENT ---")

    name = get_student_name()
    mark = get_student_mark()
    grade = get_grade(mark)

    student = {
        "name": name,
        "mark": mark,
        "grade": grade
    }

    students.append(student)

    print("\nStudent added successfully!")
    print("Name:", name)
    print("Mark:", mark)
    print("Grade:", grade)


# Step 6: Display students and statistics
def show_students_and_statistics():

    if len(students) == 0:
        print("\nNo student records available.")
        return

    print("\n========== STUDENT RECORDS ==========")

    print("-" * 45)
    print(f"{'NAME':<20}{'MARK':<10}{'GRADE':<10}")
    print("-" * 45)

    for student in students:

        print(
            f"{student['name']:<20}"
            f"{student['mark']:<10}"
            f"{student['grade']:<10}"
        )

    print("-" * 45)

    # Calculate statistics
    marks = [student["mark"] for student in students]

    average = sum(marks) / len(marks)

    highest = max(students, key=lambda s: s["mark"])
    lowest = min(students, key=lambda s: s["mark"])

    #print("\n========== CLASS STATISTICS ==========")

    #print("Total Students:", len(students))

    print("Average:", round(average, 2))

    print(
        "Highest:",
        highest["mark"],
        "-",
        highest["name"]
    )

    print(
        "Lowest:",
        lowest["mark"],
        "-",
        lowest["name"]
    )

    print("======================================")


# Step 7: Main menu
def main():

    while True:

        print("\n================================")
        print("      STUDENT GRADE MANAGER")
        print("================================")

        print("1. Add Student")
        print("2. Show Students and Statistics")
        print("3. Quit")

        print("================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            show_students_and_statistics()

        elif choice == "3":
            print("Thank you for using Student Grade Manager!")
            break

        else:
            print("Invalid choice! Please select 1, 2 or 3.")


# Step 8: Run program
if __name__ == "__main__":
    main()
