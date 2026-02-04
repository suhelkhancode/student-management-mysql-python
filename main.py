import mysql.connector
from mysql.connector import Error

def create_connection():
    connection = None
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="your_username",
            password="your_password",
            database="student"
        )
        print("Connection to MySQL DB successful")
    except Error as e:
        print(f"The error '{e}' occurred")
    return connection

def fetch_all_students(connection):
    cursor = connection.cursor()
    query = "SELECT * FROM students"
    cursor.execute(query)
    rows = cursor.fetchall()
    for row in rows:
        print(row)

def fetch_student(connection, student_id):
    cursor = connection.cursor()
    query = f"SELECT * FROM students WHERE id={student_id}"
    cursor.execute(query)
    row = cursor.fetchone()
    if row:
        print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, Gender: {row[3]}, Roll Number: {row[4]}")
    else:
        print("No student found with this id")

def add_student(connection, student_name, student_age, student_gender, student_roll_number) -> None:
    cursor = connection.cursor()
    query = f"INSERT INTO students (id, name, age, gender, roll_number) VALUES (NULL, '{student_name}', {student_age}, '{student_gender}', {student_roll_number})"
    cursor.execute(query)
    connection.commit()
    print("Student added successfully")

def update_student(connection, student_id, student_name, student_age, student_gender, student_roll_number):
    cursor = connection.cursor()
    query = f"UPDATE students SET name='{student_name}', age={student_age}, gender='{student_gender}', roll_number={student_roll_number} WHERE id={student_id}"
    cursor.execute(query)
    connection.commit()
    print("Student updated successfully")

def delete_student(connection, student_id):
    cursor = connection.cursor()
    query = f"DELETE FROM students WHERE id={student_id}"
    cursor.execute(query)
    connection.commit()
    print("Student deleted successfully")

def main():
    connection = create_connection()
    while True:
        print("\n1. Fetch all students")
        print("2. Fetch a student")
        print("3. Add a student")
        print("4. Update a student")
        print("5. Delete a student")
        print("6. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            fetch_all_students(connection)
        elif choice == 2:
            student_id = int(input("Enter student ID: "))
            fetch_student(connection, student_id)
        elif choice == 3:
            student_name = input("Enter student name: ")
            student_age = int(input("Enter student age: "))
            student_gender = input("Enter student gender: ")
            student_roll_number = int(input("Enter student roll number: "))
            add_student(connection, student_name, student_age, student_gender, student_roll_number)
        elif choice == 4:
            student_id = int(input("Enter student ID: "))
            student_name = input("Enter student name: ")
            student_age = int(input("Enter student age: "))
            student_gender = input("Enter student gender: ")
            student_roll_number = int(input("Enter student roll number: "))
            update_student(connection, student_id, student_name, student_age, student_gender, student_roll_number)
        elif choice == 5:
            student_id = int(input("Enter student ID: "))
            delete_student(connection, student_id)
        elif choice == 6:
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
