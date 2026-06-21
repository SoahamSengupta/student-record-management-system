from database import get_connection


def add_student():
    try:
        name = input("Enter Student Name: ")
        email = input("Enter Student Email: ")
        course = input("Enter Course: ")
        marks = float(input("Enter Marks: "))

        connection = get_connection()
        cursor = connection.cursor()

        query = """
        INSERT INTO students (name, email, course, marks)
        VALUES (%s, %s, %s, %s)
        """

        values = (name, email, course, marks)

        cursor.execute(query, values)
        connection.commit()

        print("Student added successfully!")

    except Exception as e:
        print("Error:", e)

    finally:
        if 'cursor' in locals():
            cursor.close()

        if 'connection' in locals():
            connection.close()


def view_students():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    print("\n----- STUDENT RECORDS -----")

    for student in students:
        print(f"""
    Student ID : {student[0]}
    Name       : {student[1]}
    Email      : {student[2]}
    Course     : {student[3]}
    Marks      : {student[4]}
    ------------------------------
    """)

    cursor.close()
    connection.close()

def update_student():
    student_id = int(input("Enter Student ID to update: "))

    new_name = input("Enter New Name: ")
    new_email = input("Enter New Email: ")
    new_course = input("Enter New Course: ")
    new_marks = float(input("Enter New Marks: "))

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    UPDATE students
    SET name=%s, email=%s, course=%s, marks=%s
    WHERE student_id=%s
    """

    values = (
        new_name,
        new_email,
        new_course,
        new_marks,
        student_id
    )

    cursor.execute(query, values)
    connection.commit()

    if cursor.rowcount > 0:
        print("Student updated successfully!")
    else:
        print("Student ID not found!")

    cursor.close()
    connection.close()

def delete_student():
    student_id = int(input("Enter Student ID to delete: "))

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    DELETE FROM students
    WHERE student_id=%s
    """

    cursor.execute(query, (student_id,))
    connection.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student ID not found!")

    cursor.close()
    connection.close()

def search_student():
    student_id = int(input("Enter Student ID: "))

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT * FROM students
    WHERE student_id = %s
    """

    cursor.execute(query, (student_id,))

    student = cursor.fetchone()

    if student:
        print("\nStudent Found:")
        print(f"""
        Student ID : {student[0]}
        Name       : {student[1]}
        Email      : {student[2]}
        Course     : {student[3]}
        Marks      : {student[4]}
        """)
    else:
        print("Student not found!")

    cursor.close()
    connection.close()

def top_performer():
    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT * FROM students
    ORDER BY marks DESC
    LIMIT 1
    """

    cursor.execute(query)

    student = cursor.fetchone()

    if student:
        print("\nTop Performer:")
        print(f"""
        Student ID : {student[0]}
        Name       : {student[1]}
        Email      : {student[2]}
        Course     : {student[3]}
        Marks      : {student[4]}
        """)
    else:
        print("No student records found!")

    cursor.close()
    connection.close()

def average_marks():
    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT AVG(marks)
    FROM students
    """

    cursor.execute(query)

    result = cursor.fetchone()

    if result and result[0] is not None:
        print(f"\nAverage Marks: {round(result[0], 2)}")
    else:
        print("No student records found!")

    cursor.close()
    connection.close()


while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Search Student")
    print("6. Top Performer")
    print("7. Average Marks")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        update_student()
    
    elif choice == "4":
        delete_student()

    elif choice == "5":
        search_student()
    
    elif choice == "6":
        top_performer()

    elif choice == "7":
        average_marks()

    elif choice == "8":
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Try again.")