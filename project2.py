students = []

# 1. Add Student
def add_student():
    student_id = int(input("Enter Student ID: "))

    for student in students:
        if student["id"] == student_id:
            print("Student ID Already Exists!")
            return

    name = input("Enter Student Name: ")
    age = int(input("Enter Age: "))
    marks = int(input("Enter Marks: "))

    if age <= 0 or marks < 0 or marks > 100:
        print("Invalid Age or Marks!")
        return

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "marks": marks
    }

    students.append(student)
    print("Student Added Successfully!")

# 2. View Students
def view_students():
    if len(students) == 0:
        print("No Students Found")
    else:
        for student in students:
            print("-------------------")
            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Marks:", student["marks"])

# 3. Search Student
def search_student():
    search_id = int(input("Enter Student ID: "))

    for student in students:
        if student["id"] == search_id:
            print("Student Found!")
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Marks:", student["marks"])
            return

    print("Student Not Found!")

# 4. Update Student
def update_student():
    search_id = int(input("Enter Student ID: "))

    for student in students:
        if student["id"] == search_id:
            new_name = input("Enter New Name: ")
            new_age = int(input("Enter New Age: "))
            new_marks = int(input("Enter New Marks: "))

            if new_age <= 0 or new_marks < 0 or new_marks > 100:
                print("Invalid Age or Marks!")
                return

            student["name"] = new_name
            student["age"] = new_age
            student["marks"] = new_marks

            print("Student Updated Successfully!")
            return

    print("Student Not Found!")

# 5. Delete Student
def delete_student():
    search_id = int(input("Enter Student ID: "))

    for student in students:
        if student["id"] == search_id:
            students.remove(student)
            print("Student Deleted Successfully!")
            return

    print("Student Not Found!")

# 6. Calculate Average
def calculate_average():
    if len(students) == 0:
        print("No Students Found")
        return

    total = 0
    for student in students:
        total = total + student["marks"]

    average = total / len(students)

    print("Total Marks:", total)
    print("Average Marks:", average)

# Main Menu
while True:
    print("\n===== STUDENT MANAGEMENT =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Calculate Average")
    print("7. Exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:
        add_student()
    elif choice == 2:
        view_students()
    elif choice == 3:
        search_student()
    elif choice == 4:
        update_student()
    elif choice == 5:
        delete_student()
    elif choice == 6:
        calculate_average()
    elif choice == 7:
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")