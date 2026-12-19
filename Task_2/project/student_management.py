import json


def load_students():
    try:
        with open("students.json", "r") as file:
            data = file.read()
            if data.strip() == "":
                return {}
            return json.loads(data)
    except FileNotFoundError:
        return {}
    except ValueError:
        print("Could not read students.json. Check the file before continuing.")
        exit()


def save_students(students):
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)


def get_roll():
    roll = input("Enter roll number: ").strip().upper()
    while roll == "":
        roll = input("Roll number cannot be empty. Try again: ").strip().upper()
    return roll


def add_student(students):
    name = input("Enter name: ").strip()
    if name == "":
        print("Name cannot be empty")
        return

    roll = get_roll()
    if roll in students:
        print("Roll number already exists")
        return

    marks = []
    for i in range(1, 6):
        while True:
            try:
                mark = float(input("Marks in subject " + str(i) + ": "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                print("Enter marks between 0 and 100")
            except ValueError:
                print("Please enter a number")

    students[roll] = {"name": name, "marks": marks}
    save_students(students)
    print("Student added successfully")


def show_student(roll, student):
    print("Name:", student["name"])
    print("Roll number:", roll)
    print("Marks:", student["marks"])


def view_students(students):
    if len(students) == 0:
        print("No students saved")
    for roll in students:
        print()
        show_student(roll, students[roll])


def search_student(students):
    roll = get_roll()
    if roll in students:
        show_student(roll, students[roll])
    else:
        print("Student not found")


def average_marks(students):
    roll = get_roll()
    if roll in students:
        marks = students[roll]["marks"]
        average = sum(marks) / len(marks)
        print("Average marks:", round(average, 2))
    else:
        print("Student not found")


students = load_students()

while True:
    print()
    print("Student Management System")
    print("1. Add student")
    print("2. View all students")
    print("3. Search student by roll number")
    print("4. Calculate average marks")
    print("5. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_student(students)
    elif choice == "2":
        view_students(students)
    elif choice == "3":
        search_student(students)
    elif choice == "4":
        average_marks(students)
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Please choose a number from 1 to 5")
