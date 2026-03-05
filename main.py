from database import DatabaseManager
import pandas as pd

def main_menu():
    print("\n" + "="*40)
    print("      SCHOOL MANAGEMENT SYSTEM")
    print("="*40)
    print("1. Manage Teachers")
    print("2. Manage Students")
    print("3. Exit System")
    return input("\nSelect action: ")

def teachers_menu():
    print("\n--- Teacher Management ---")
    print("1. Add New Teacher")
    print("2. View All Teachers")
    print("3. Search Teacher (Name/Emp ID)")
    print("4. Delete Teacher")
    print("5. Back to Main Menu")
    return input("Select action: ")

def students_menu():
    print("\n--- Student Management ---")
    print("1. Register Student")
    print("2. View All Students")
    print("3. Search Student (Name/Reg ID)")
    print("4. Delete Student")
    print("5. Update Student Info")
    print("6. Back to Main Menu")
    return input("Select action: ")

def main():
    db = DatabaseManager()

    while True:
        choice = main_menu()
        
        # --- TEACHER SECTION ---
        if choice == '1':
            while True:
                option = teachers_menu()
                if option == '1':
                    emp_id = input("Employee ID (Unique): ")
                    name = input("Full Name: ")
                    qual = input("Qualification: ")
                    contact = input("Contact: ")
                    email = input("Email: ")
                    faculty = input("Faculty: ")
                    address = input("Address: ")
                    try:
                        db.add_teacher(emp_id, name, qual, contact, email, faculty, address)
                        print(f"Teacher {name} added!")
                    except Exception as e:
                        print(f"Error: {e}")

                elif option == '2':
                    cols = ["ID", "Emp ID", "Name", "Qual", "Contact", "Email", "Faculty", "Address", "Hired"]
                    df = pd.DataFrame(db.view_teachers(), columns=cols)
                    print("\n", df.to_string(index=False))

                elif option == '3':
                    term = input("Enter Name or Employee ID to search: ")
                    results = db.search_teachers(term)
                    if results:
                        cols = ["ID", "Emp ID", "Name", "Qual", "Contact", "Email", "Faculty", "Address", "Hired"]
                        print("\n", pd.DataFrame(results, columns=cols).to_string(index=False))
                    else:
                        print("No teachers found.")

                elif option == '4':
                    t_id = input("Enter Database ID to delete: ")
                    db.delete_teacher(t_id)
                    print("Teacher deleted.")

                elif option == '5':
                    break

        # --- STUDENT SECTION ---
        elif choice == '2':
            while True:
                option = students_menu()
                if option == '1':
                    reg_id = input("Reg ID (Unique): ")
                    name = input("Full Name: ")
                    dob = input("DOB (YYYY-MM-DD): ")
                    gender = input("Gender: ")
                    grade = input("Grade Level: ")
                    contact = input("Contact: ")
                    p_contact = input("Parent Contact: ")
                    email = input("Email: ")
                    address = input("Address: ")
                    try:
                        db.add_student(reg_id, name, dob, gender, grade, contact, p_contact, email, address)
                        print(f"Student {name} registered!")
                    except Exception as e:
                        print(f"Error: {e}")

                elif option == '2':
                    cols = ["ID", "Reg ID", "Name", "DOB", "Gender", "Grade", "Contact", "Parent", "Email", "Address", "Joined"]
                    df = pd.DataFrame(db.view_students(), columns=cols)
                    print("\n", df.to_string(index=False))

                elif option == '3':
                    term = input("Enter Name or Reg ID to search: ")
                    results = db.search_students(term)
                    if results:
                        cols = ["ID", "Reg ID", "Name", "DOB", "Gender", "Grade", "Contact", "Parent", "Email", "Address", "Joined"]
                        print("\n", pd.DataFrame(results, columns=cols).to_string(index=False))
                    else:
                        print("No students found.")

                elif option == '4':
                    s_id = input("Enter Database ID to delete: ")
                    db.delete_student(s_id)
                    print("Student deleted.")
                
                elif option == '5':
                    try:
                        s_id = int(input("Enter Database ID to update: "))
                        updates = {}
                        print("(Leave blank to skip field)")
                        name = input("New Name: "); 
                        if name: updates["name"] = name
                        grade = input("New Grade: "); 
                        if grade: updates["grade_level"] = grade
                        email = input("New Email: "); 
                        if email: updates["email"] = email
                        
                        if updates:
                            db.update_student(s_id, updates)
                            print("Update successful!")
                    except ValueError:
                        print("Invalid ID.")

                elif option == '6':
                    break

        elif choice == '3':
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()