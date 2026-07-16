import sqlite3

conn = sqlite3.connect("maktab.db")
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS student(
               id INTEGER PRIMARY KEY,
               name TEXT,
               age INTEGER
               )
""")



cursor.execute('SELECT COUNT(*) FROM students')
if cursor.fetchone()[0] == 0:
    cursor.execute("""
    INSERT INTO students (name,age)
    VALUES
                   ("Ali",20),
                   ("Vali",21),
                   ("Hasan",19),
                   ("Husan",22),
                   ("Dilshod",23),
                   ("Aziza",20)

""")
    
print("Barcha talabalar ro'yhati")

cursor.execute("SELECT * FROM students")
students = cursor.fetchall()
for student in students:
    print(f"ID {student[0]} | Ism: {student[1]} | Yosh: {student[2]}")


print("yoshi 20ga teng bo'lgan talabalar")

cursor.execute("SELECT * FROM students WHERE age=20")
age_20_student = cursor.fetchall()
for student in students:
    print(f"ID {student[0]} | Ism: {student[1]} | Yosh: {student[2]}")



cursor.execute("DELETE FROM student WHERE id=1")
conn.commit()
print("idsi 1ga teng bo'lgan talaba o'chirildi")


cursor.execute("UPDATE students SET age = 23 WHERE id = 3")
conn.commit()
print("Talaba yoshi yangilandi.")


print("Yakuniy natija:")

cursor.execute("SELECT * FROM students")
for student in cursor.fetchall():
    print(f"ID: {student[0]} | Ism: {student[1]} | Yosh: {student[2]}")

conn.close()