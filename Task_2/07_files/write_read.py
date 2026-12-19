text = input("Enter some text: ")

with open("message.txt", "w") as file:
    file.write(text)

with open("message.txt", "r") as file:
    print("Saved text:", file.read())
