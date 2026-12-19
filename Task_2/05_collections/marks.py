marks = []

for i in range(5):
    mark = float(input("Enter marks: "))
    marks.append(mark)

total = sum(marks)
print("Total:", total)
print("Average:", total / 5)
print("Highest:", max(marks))
print("Lowest:", min(marks))
