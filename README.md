# Task 2 — Python Beginner Challenge

**Astuti Verma**  
Communication and Computer Engineering · 1st year

## Run the exercises

Install Python 3 and open the extracted Task_2 folder in VS Code. Open the terminal and run:

```
python 01_basics/hello.py
```

On Windows you can also use `py`. On Linux or macOS use `python3` if needed. No extra packages are required.

The seven numbered folders cover variables, operators, conditions, loops, collections, functions and file handling. Each script runs independently. For the file exercises, run save_student.py and read_student.py from the same working directory so they use the same student.txt.

## Student Management System

From the Task_2 folder, run:

```
cd project
python student_management.py
```

1. Choose **1** to add a name, a unique roll number and five marks from 0 to 100.
2. Choose **2** to see all records.
3. Choose **3** and enter a roll number to find one student.
4. Choose **4** and enter a roll number to calculate the mean of the five marks.
5. Choose **5** to exit.

The first saved record creates students.json in the current working directory. Start the program from the same directory each time to load your records. The screenshots use fictional sample data. The project starts with no records.

## Python concepts

A dictionary stores each student under their roll number. A list holds the five marks. The average is the sum of that list divided by its length. A while loop repeats the menu, and if-elif statements call the function for each choice. A for loop collects marks. The program uses try-except to handle non-numeric marks and a missing file. The built-in json module saves and loads the dictionary.

## Sample runs

![Adding a student](screenshots/add.png)
![Viewing saved records](screenshots/view.png)
![Searching by roll number](screenshots/search.png)
![Calculating average marks](screenshots/average.png)
