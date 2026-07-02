from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")

# Create Database
db = client["StudentDB"]

# Create Collection
students = db["StudentRecords"]


# Add Student
def add_student():
    roll = int(input("Enter Roll Number: "))
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course: ")

    student = {
        "roll": roll,
        "name": name,
        "age": age,
        "course": course
    }

    students.insert_one(student)
    print("Student Record Added Successfully!")


# View Students
def view_students():
    print("\n------ Student Records ------")
    for student in students.find():
        print(f"Roll No : {student['roll']}")
        print(f"Name    : {student['name']}")
        print(f"Age     : {student['age']}")
        print(f"Course  : {student['course']}")
        print("-" * 30)


# Search Student
def search_student():
    roll = int(input("Enter Roll Number to Search: "))
    student = students.find_one({"roll": roll})

    if student:
        print("\nStudent Found")
        print(student)
    else:
        print("Student Not Found!")


# Update Student
def update_student():
    roll = int(input("Enter Roll Number to Update: "))

    new_name = input("Enter New Name: ")
    new_age = int(input("Enter New Age: "))
    new_course = input("Enter New Course: ")

    result = students.update_one(
        {"roll": roll},
        {"$set": {
            "name": new_name,
            "age": new_age,
            "course": new_course
        }}
    )

    if result.modified_count > 0:
        print("Record Updated Successfully!")
    else:
        print("Student Not Found!")


# Delete Student
def delete_student():
    roll = int(input("Enter Roll Number to Delete: "))

    result = students.delete_one({"roll": roll})

    if result.deleted_count > 0:
        print("Record Deleted Successfully!")
    else:
        print("Student Not Found!")


# Menu
while True:
    print("\n===== STUDENT RECORD MANAGEMENT =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Please Try Again.")