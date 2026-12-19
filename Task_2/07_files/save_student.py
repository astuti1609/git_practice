name = input("Enter student name: ")
marks = input("Enter marks: ")

with open("student.txt", "w") as file:
    file.write("Name: " + name + "\n")
    file.write("Marks: " + marks)

with open("student.txt", "r") as file:
    print(file.read())
