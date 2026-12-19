def average(marks):
    return sum(marks) / len(marks)


marks = []
for i in range(5):
    mark = float(input("Enter marks: "))
    marks.append(mark)

print("Average:", average(marks))
