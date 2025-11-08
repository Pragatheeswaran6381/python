import sqlite3

try:
    connection = sqlite3.connect('k.pragathees_dp.db')
    cursor = connection.cursor()
    insert_data_query = """
         INSERT INTO student(name,email,course,cgpa) VALUES (?,?,?,?)
         """
    student_records = [
        ("kiran", "kiran@gmail.com","ece", 7.8),
        ("chantra","chantra@gmail.com","aiml", 6.9),
        ("prakash","prakash@gmail.com","aids" , 7.2),
        ("sri","sri@gmail.com","aids",8.8)
        ]
    cursor.executemany(insert_data_query, student_records)
    connection.commit()
    print("All student Records Inserted successfully")
except sqlite3.Error as error:
     print(error)
finally:
    cursor.close()
    connection.close()
