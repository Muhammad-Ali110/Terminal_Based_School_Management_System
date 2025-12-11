# ======================= SCHOOL MANAGEMENT SYSTEM (PYTHON) =======================
import os
import json
from datetime import datetime

# ======================= DATA STORAGE =======================
# We'll use simple text files to store data
STUDENTS_FILE = "students.json"
TEACHERS_FILE = "teachers.json"

# Initialize files if they don't exist
if not os.path.exists(STUDENTS_FILE):
    with open(STUDENTS_FILE, 'w') as f:
        json.dump([], f)

if not os.path.exists(TEACHERS_FILE):
    with open(TEACHERS_FILE, 'w') as f:
        json.dump([], f)

# ======================= HELPER FUNCTIONS =======================
def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def press_enter():
    """Wait for Enter key press"""
    input("\nPress Enter to continue...")

def load_data(filename):
    """Load data from JSON file"""
    try:
        with open(filename, 'r') as f:
            return json.load(f)
    except:
        return []

def save_data(filename, data):
    """Save data to JSON file"""
    with open(filename, 'w') as f:
        json.dump(data, f)

def display_table(headers, data, row_getter):
    """Display data in a table format"""
    # Print headers
    for header in headers:
        print(f"{header:<15}", end="")
    print("\n" + "-" * (15 * len(headers)))
    
    # Print data rows
    for item in data:
        row = row_getter(item)
        for value in row:
            print(f"{str(value):<15}", end="")
        print()

# ======================= LOGIN SYSTEM =======================
def admin_login():
    """Admin login function"""
    clear_screen()
    print("=" * 50)
    print("SCHOOL MANAGEMENT SYSTEM")
    print("=" * 50)
    
    username = input("Username: ")
    password = input("Password: ")
    
    if username == "admin" and password == "1234":
        print("\n✅ Login successful!")
        press_enter()
        return True
    else:
        print("\n❌ Invalid credentials. Try again!")
        press_enter()
        return False

# ======================= STUDENT FUNCTIONS =======================
def add_student():
    """Add a new student"""
    clear_screen()
    print("ADD NEW STUDENT")
    print("-" * 30)
    
    # Get student data
    student_id = input("Enter Student ID: ")
    name = input("Enter Full Name: ")
    roll_no = input("Enter Roll Number: ")
    class_section = input("Enter Class/Section: ")
    marks = input("Enter Marks: ")
    
    # Validate marks
    try:
        marks = float(marks)
    except:
        print("❌ Invalid marks! Please enter a number.")
        press_enter()
        return
    
    # Create student dictionary
    student = {
        'id': student_id,
        'name': name,
        'roll_no': roll_no,
        'class_section': class_section,
        'marks': marks
    }
    
    # Load existing students
    students = load_data(STUDENTS_FILE)
    
    # Check if ID already exists
    for s in students:
        if s['id'] == student_id:
            print(f"❌ Student with ID {student_id} already exists!")
            press_enter()
            return
    
    # Add new student
    students.append(student)
    
    # Save to file
    save_data(STUDENTS_FILE, students)
    
    print(f"\n✅ Student '{name}' added successfully!")
    press_enter()

def view_students():
    """View all students"""
    clear_screen()
    print("ALL STUDENTS")
    print("-" * 60)
    
    students = load_data(STUDENTS_FILE)
    
    if not students:
        print("No student records found.")
        press_enter()
        return
    
    # Define table headers and how to get data for each row
    headers = ["ID", "Name", "Roll No", "Class", "Marks"]
    
    def get_student_row(student):
        return [student['id'], student['name'], student['roll_no'], 
                student['class_section'], student['marks']]
    
    display_table(headers, students, get_student_row)
    press_enter()

def search_student():
    """Search for a student by ID"""
    clear_screen()
    print("SEARCH STUDENT")
    print("-" * 30)
    
    student_id = input("Enter Student ID to search: ")
    
    students = load_data(STUDENTS_FILE)
    
    found = False
    for student in students:
        if student['id'] == student_id:
            print("\n✅ Student Found:")
            print("-" * 30)
            print(f"ID: {student['id']}")
            print(f"Name: {student['name']}")
            print(f"Roll No: {student['roll_no']}")
            print(f"Class/Section: {student['class_section']}")
            print(f"Marks: {student['marks']}")
            found = True
            break
    
    if not found:
        print(f"\n❌ No student found with ID: {student_id}")
    
    press_enter()

def delete_student():
    """Delete a student by ID"""
    clear_screen()
    print("DELETE STUDENT")
    print("-" * 30)
    
    student_id = input("Enter Student ID to delete: ")
    
    students = load_data(STUDENTS_FILE)
    
    # Create new list without the student to delete
    new_students = []
    deleted_name = ""
    
    for student in students:
        if student['id'] != student_id:
            new_students.append(student)
        else:
            deleted_name = student['name']
    
    # Check if any student was deleted
    if len(new_students) == len(students):
        print(f"\n❌ No student found with ID: {student_id}")
    else:
        # Save updated list
        save_data(STUDENTS_FILE, new_students)
        print(f"\n✅ Student '{deleted_name}' deleted successfully!")
    
    press_enter()

def sort_students_by_marks():
    """Sort and display students by marks"""
    clear_screen()
    print("STUDENTS SORTED BY MARKS (Highest to Lowest)")
    print("-" * 60)
    
    students = load_data(STUDENTS_FILE)
    
    if not students:
        print("No student records found.")
        press_enter()
        return
    
    # Sort students by marks (highest first)
    sorted_students = sorted(students, key=lambda x: x['marks'], reverse=True)
    
    headers = ["ID", "Name", "Roll No", "Class", "Marks"]
    
    def get_student_row(student):
        return [student['id'], student['name'], student['roll_no'], 
                student['class_section'], student['marks']]
    
    display_table(headers, sorted_students, get_student_row)
    press_enter()

# ======================= TEACHER FUNCTIONS =======================
def add_teacher():
    """Add a new teacher"""
    clear_screen()
    print("ADD NEW TEACHER")
    print("-" * 30)
    
    # Get teacher data
    teacher_id = input("Enter Teacher ID: ")
    name = input("Enter Name: ")
    subject = input("Enter Subject: ")
    qualification = input("Enter Qualification: ")
    
    # Create teacher dictionary
    teacher = {
        'id': teacher_id,
        'name': name,
        'subject': subject,
        'qualification': qualification
    }
    
    # Load existing teachers
    teachers = load_data(TEACHERS_FILE)
    
    # Check if ID already exists
    for t in teachers:
        if t['id'] == teacher_id:
            print(f"❌ Teacher with ID {teacher_id} already exists!")
            press_enter()
            return
    
    # Add new teacher
    teachers.append(teacher)
    
    # Save to file
    save_data(TEACHERS_FILE, teachers)
    
    print(f"\n✅ Teacher '{name}' added successfully!")
    press_enter()

def view_teachers():
    """View all teachers"""
    clear_screen()
    print("ALL TEACHERS")
    print("-" * 60)
    
    teachers = load_data(TEACHERS_FILE)
    
    if not teachers:
        print("No teacher records found.")
        press_enter()
        return
    
    headers = ["ID", "Name", "Subject", "Qualification"]
    
    def get_teacher_row(teacher):
        return [teacher['id'], teacher['name'], teacher['subject'], 
                teacher['qualification']]
    
    display_table(headers, teachers, get_teacher_row)
    press_enter()

def search_teacher():
    """Search for a teacher by ID"""
    clear_screen()
    print("SEARCH TEACHER")
    print("-" * 30)
    
    teacher_id = input("Enter Teacher ID to search: ")
    
    teachers = load_data(TEACHERS_FILE)
    
    found = False
    for teacher in teachers:
        if teacher['id'] == teacher_id:
            print("\n✅ Teacher Found:")
            print("-" * 30)
            print(f"ID: {teacher['id']}")
            print(f"Name: {teacher['name']}")
            print(f"Subject: {teacher['subject']}")
            print(f"Qualification: {teacher['qualification']}")
            found = True
            break
    
    if not found:
        print(f"\n❌ No teacher found with ID: {teacher_id}")
    
    press_enter()

def delete_teacher():
    """Delete a teacher by ID"""
    clear_screen()
    print("DELETE TEACHER")
    print("-" * 30)
    
    teacher_id = input("Enter Teacher ID to delete: ")
    
    teachers = load_data(TEACHERS_FILE)
    
    # Create new list without the teacher to delete
    new_teachers = []
    deleted_name = ""
    
    for teacher in teachers:
        if teacher['id'] != teacher_id:
            new_teachers.append(teacher)
        else:
            deleted_name = teacher['name']
    
    # Check if any teacher was deleted
    if len(new_teachers) == len(teachers):
        print(f"\n❌ No teacher found with ID: {teacher_id}")
    else:
        # Save updated list
        save_data(TEACHERS_FILE, new_teachers)
        print(f"\n✅ Teacher '{deleted_name}' deleted successfully!")
    
    press_enter()

# ======================= MENU FUNCTIONS =======================
def student_menu():
    """Student management menu"""
    while True:
        clear_screen()
        print("=" * 50)
        print("STUDENT MANAGEMENT")
        print("=" * 50)
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Sort Students by Marks")
        print("6. Back to Main Menu")
        print("-" * 50)
        
        choice = input("Enter your choice (1-6): ")
        
        if choice == '1':
            add_student()
        elif choice == '2':
            view_students()
        elif choice == '3':
            search_student()
        elif choice == '4':
            delete_student()
        elif choice == '5':
            sort_students_by_marks()
        elif choice == '6':
            break
        else:
            print("❌ Invalid choice! Please enter 1-6.")
            press_enter()

def teacher_menu():
    """Teacher management menu"""
    while True:
        clear_screen()
        print("=" * 50)
        print("TEACHER MANAGEMENT")
        print("=" * 50)
        print("1. Add Teacher")
        print("2. View All Teachers")
        print("3. Search Teacher")
        print("4. Delete Teacher")
        print("5. Back to Main Menu")
        print("-" * 50)
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == '1':
            add_teacher()
        elif choice == '2':
            view_teachers()
        elif choice == '3':
            search_teacher()
        elif choice == '4':
            delete_teacher()
        elif choice == '5':
            break
        else:
            print("❌ Invalid choice! Please enter 1-5.")
            press_enter()

def reports_menu():
    """Reports and sorting menu"""
    while True:
        clear_screen()
        print("=" * 50)
        print("REPORTS & SORTING")
        print("=" * 50)
        print("1. View All Students")
        print("2. View All Teachers")
        print("3. Students Sorted by Marks")
        print("4. Back to Main Menu")
        print("-" * 50)
        
        choice = input("Enter your choice (1-4): ")
        
        if choice == '1':
            view_students()
        elif choice == '2':
            view_teachers()
        elif choice == '3':
            sort_students_by_marks()
        elif choice == '4':
            break
        else:
            print("❌ Invalid choice! Please enter 1-4.")
            press_enter()

def main_menu():
    """Main menu of the system"""
    while True:
        clear_screen()
        print("=" * 50)
        print("SCHOOL MANAGEMENT SYSTEM - MAIN MENU")
        print("=" * 50)
        print("1. Student Management")
        print("2. Teacher Management")
        print("3. Reports & Sorting")
        print("4. Exit")
        print("-" * 50)
        
        choice = input("Enter your choice (1-4): ")
        
        if choice == '1':
            student_menu()
        elif choice == '2':
            teacher_menu()
        elif choice == '3':
            reports_menu()
        elif choice == '4':
            print("\n👋 Thank you for using School Management System!")
            print("Goodbye!")
            break
        else:
            print("❌ Invalid choice! Please enter 1-4.")
            press_enter()

# ======================= MAIN PROGRAM =======================
if __name__ == "__main__":
    # Try to login
    logged_in = False
    
    while not logged_in:
        logged_in = admin_login()
    
    # Start main menu
    main_menu()