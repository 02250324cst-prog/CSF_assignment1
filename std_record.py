students = []

def displayMenu():
    print("\n----- Student Record Manager -----")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student by ID")
    print("4. Show Statistics")
    print("5. Save to File")
    print("6. Load from File")
    print("7. Exit")


def addStudent():
    student_id = input("Enter Student ID: ")
    name = input("Enter Name: ")

    while True:
        try:
            age = int(input("Enter Age: "))
            if age <= 0:
                print("Age must be greater than 0.")
            else:
                break
        except ValueError:
            print("Invalid input. Enter a valid age.")

    while True:
        try:
            marks = float(input("Enter Marks: "))
            if 0 <= marks <= 100:
                break
            else:
                print("Marks must be between 0 and 100.")
        except ValueError:
            print("Invalid input. Enter valid marks.")

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "marks": marks
    }

    students.append(student)
    print("Student added successfully.")


def displayStudents():
    if len(students) == 0:
        print("No student records available.")
        return

    print("\n{:<10} {:<20} {:<10} {:<10}".format("ID", "Name", "Age", "Marks"))
    print("-" * 50)

    for student in students:
        print("{:<10} {:<20} {:<10} {:<10}".format(
            student["id"],
            student["name"],
            student["age"],
            student["marks"]
        ))


def searchStudent():
    search_id = input("Enter Student ID to search: ")

    for student in students:
        if student["id"] == search_id:
            print("\nStudent Found:")
            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Marks:", student["marks"])
            return

    print("Student not found.")


def calculateStatistics():
    if len(students) == 0:
        print("No records available for statistics.")
        return

    marks_list = []

    for student in students:
        marks_list.append(student["marks"])

    highest = max(marks_list)
    lowest = min(marks_list)
    average = sum(marks_list) / len(marks_list)

    print("\nStatistics:")
    print("Highest Marks:", highest)
    print("Lowest Marks:", lowest)
    print("Average Marks:", round(average, 2))


def saveToFile():
    if len(students) == 0:
        print("No records to save.")
        return

    file = open("students.txt", "w")

    for student in students:
        line = f"{student['id']},{student['name']},{student['age']},{student['marks']}\n"
        file.write(line)

    file.close()
    print("Records saved successfully to students.txt")


def loadFromFile():
    global students

    try:
        file = open("students.txt", "r")
        students = []

        for line in file:
            data = line.strip().split(",")

            student = {
                "id": data[0],
                "name": data[1],
                "age": int(data[2]),
                "marks": float(data[3])
            }

            students.append(student)

        file.close()
        print("Records loaded successfully.")

    except FileNotFoundError:
        print("File not found. No saved records available.")


while True:
    displayMenu()

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            addStudent()

        elif choice == 2:
            displayStudents()

        elif choice == 3:
            searchStudent()

        elif choice == 4:
            calculateStatistics()

        elif choice == 5:
            saveToFile()

        elif choice == 6:
            loadFromFile()

        elif choice == 7:
            print("Exiting program... Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1-7.")

    except ValueError:
        print("Please enter a valid number.")