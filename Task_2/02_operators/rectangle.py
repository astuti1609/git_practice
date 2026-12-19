length = float(input("Enter length: "))
width = float(input("Enter width: "))

if length > 0 and width > 0:
    print("Area:", length * width)
    print("Perimeter:", 2 * (length + width))
else:
    print("Both sides must be positive")
