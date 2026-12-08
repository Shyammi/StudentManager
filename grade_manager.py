students = {
    "Shyam":95,
    "Sundar": 70,
    "Sangeetha ": 89,
    "Tarun": 100,
    "Ramesh": 60,
    "Rahul": 50,
    "Rajesh": 40
}

def CalculateGrade(score:int):
    if score >= 90 and score <= 100:
        return 'A'
    elif score >= 80 and score < 90:
        return 'B'
    elif score >= 70 and score < 80:
        return 'C'
    elif score >= 60 and score < 70:
        return 'D'
    else:
        return 'F'

def AddStudent():    
    try:    
        name = input("Enter student name: ").strip()

        if name in students:
            print("Student already exists!")
            return

        marks = int(input("Enter student marks (0-100): "))

        if marks < 0 or marks > 100:
            print("Invalid marks!")
            return

        students[name] = marks
        print(f"{name} added successfully!")
    except ValueError:
        print("Invalid input. Please enter a valid score.")

def ShowResults():
    if not students:
        print("No students available.")
        return

    print("\n========== STUDENT RESULTS ==========")
    print("-" * 40)

    print(f"{'Name':<15}{'Marks':>8}{'Grade':>10}")
    print("-" * 40)

    for name, marks in students.items():
        grade = CalculateGrade(marks)
        print(f"{name:<15}{marks:>8}{grade:>10}")

    print("-" * 40)

    average = sum(students.values()) / len(students)

    highest = max(students, key=students.get)
    lowest = min(students, key=students.get)

    print(f"Average: {average}  Highest: {highest} Lowest: {lowest}")    


# Main Menu
while True:
    print("\n===== STUDENT MANAGEMENT =====")
    print("1. Add Student")
    print("2. Show Results")

    choice = input("Enter your choice: ")

    if choice == "1":
        AddStudent()

    elif choice == "2":
        ShowResults()

    else:
        print("Invalid choice. Please try again.")
        break