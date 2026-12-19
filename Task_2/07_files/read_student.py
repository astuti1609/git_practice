try:
    with open("student.txt", "r") as file:
        data = file.read()

    if data.strip() == "":
        print("The file is empty")
    else:
        print(data)
except FileNotFoundError:
    print("Student file not found")
