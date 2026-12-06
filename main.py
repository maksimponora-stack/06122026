import sqlite3
connection = sqlite3.connect("university.db")
cursor = connection.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS students (
id INTEGER PRIMARY AUTOINCREMENT,
name TEXT NOT NULL,
age INTEGER,
major TEXT
)""")

cursor.execute("""CREATE TABLE IF NOT EXISTS courses (
course_id INTEGER PRIMARY AUTOINCREMENT,
course_name TEXT NOT NULL,
instructor TEXT
)""")

cursor.execute("""CREATE TABLE IF NOT EXISTS student_courses(
student_id INTEGER,
course_id INTEGER,
FOREIGN KEY(student_id) REFERENCES students(id),
FOREIGN KEY(course_id) REFERENCES courses(course_id)
)""")
connection.commit()

def add_student():
    name = input("Вкажіть своє ім'я: ")
    age = int(input("Вкажіть свій вік: "))
    major = input("Вкажіть свою спеціальність: ")
    cursor.execute("INSERT INTO students (name, age, major) VALUES (?, ?, ?)", (name, age, major))
    connection.commit()
    print("Студента успішно додано")

def add_course():
    course_name = input("Вкажіть назву курсу: ")
    instructor = input("Вкажіть вашого викладача: ")
    cursor.execute("INSERT INTO students (course_name, instructor) VALUES (?, ?)", (course_name, instructor))
    connection.commit()
    print("Курс успішно додано")

def show_students():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    print("\n Список студентів: ")
    for student in students:
        print(student)

def show_courses():
    cursor.execute("SELECT * FROM courses")
    courses = cursor.fetchall()
    print("\n Список курсів: ")
    for course in courses:
        print(course)

def update_students():
    student_id = int(input("Вкажіть ваш ID: "))
    new_name = input("Вкажіть нове ім'я: ")
    new_age = input("Вкажіть новий вік: ")
    new_major = input("Вкажіть нову спеціальність: ")
    cursor.execute("""UPDATE students SET name = ?, age = ?, major = ? WHERE id = ?""", (new_name,new_age,new_major, student_id))
    connection.commit()
    print("Дані успішно оновлені")

while True:
    print("/n1. Додати нового студента")
    print("2. Додати новий курс")
    print("3. Показати список студентів")
    print("4. Показати список курсів")
    print("5. Зареєструвати студента на курс")
    print("6. Показати студентів на конкретному курсі")
    print("7. Вийти")

    choice = input("Оберіть опцію (1-7): ")

    if choice == "1":
        add_student()

    elif choice == "2":
        add_course()

    elif choice == "3":
        show_students()

    elif choice == "4":
        show_courses()

    elif choice == "5":
        pass

    elif choice == "6":
        pass

    elif choice == "7":
        break

    else:
        print("Некоректний вибір. Будь ласка, введіть число від 1 до 7.")