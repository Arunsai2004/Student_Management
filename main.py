students = []

def add_student():
    name = input("Enter student name: ")
    age = input("Enter student age: ")
    course = input("Enter course: ")

    students.append([name, age, course])

    print("Student added successfully")


def view_students():
    if len(students) == 0:
        print("No students found")
    else:
        for student in students:
            print("Name:", student[0])
            print("Age:", student[1])
            print("Course:", student[2])
            print("----------------")


def search_student():
    name = input("Enter student name: ")

    for student in students:
        if student[0] == name:
            print("Student found")
            print("Name:", student[0])
            print("Age:", student[1])
            print("Course:", student[2])
            return

    print("Student not found")


def delete_student():
    name = input("Enter student name: ")

    for student in students:
        if student[0] == name:
            students.remove(student)
            print("Student deleted")
            return

    print("Student not found")


while True:

    print("Student Management System")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Thank you")
        break

    else:
        print("Invalid choice")