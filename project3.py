student = []

subjects_offered = ["Math", "Science", "English", "Music"]

print("Welcome to the Student Data Organizer!")

while True:
    print("\nSelect an option:")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Update Student Information")
    print("4. Delete Student")
    print("5. Dispaly Subjects Information")
    print("6. Exit")

choice = input("Enter your choice:")
#add student
if choice=="1":
    print("\nEnter student details:")
    student_id = input("Student ID:")
    name = input("Name: ")
    age = input("Age: ")
    grade = input("Grade: ")
    dob = input("DOB: ")
    subjects = input("Subject(-): ")

    student = {
        "id": student_id,
        "name": name, 
        "age": age,
        "grade": grade,
        "dob": dob,
        "subject": subject,
    }

    student.append(student)
    print("\nStudent added successfully!")

elif choice== "2":
    print("----Dispaly All Students----")
    print(f"Student ID: {s['id']} | Name: {s['name']} | Age: {s['age']} | Grade: {s['grade']} | Subjects: {s['subjects']}")
    
elif choice== "3":
    sid= input("Enter Student ID to update: ")
    for s in students:
        if s["id"]==sid:
            s["name"]=input(f"New Name [{s['name']}]:")
            s["age"]=input(f"New age [{s['age']}]:")
            s["grade"]=input(f"New grade [{s['grade']}]:")
            print("Student Update Successfully!")
            break
        else:
            ("print(student id not found.)")

elif choice=="4":
    sid = input ("Enter student id ti delete: ")
    for s in students:
        if s['id'] == sid:
            student.remove(s)
            print("Student Deleted Successfullu!")
            break
        else:
            print("Student id not found.")

elif choice=="5":
    print("Existing the programe.")
    print("GOODBYE!")

else:
    print("Invalid choice!")




