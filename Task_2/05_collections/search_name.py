names = ["Astuti Verma", "Riya", "Aman", "Neha", "Rahul"]
name = input("Enter a name: ").strip()
found = False

for person in names:
    if person.lower() == name.lower():
        found = True
        break

if found:
    print("Name found")
else:
    print("Name not found")
