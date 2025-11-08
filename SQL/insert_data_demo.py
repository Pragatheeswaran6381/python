import sqlite3


try:
    connection = sqlite3.connect('k.pragathees_dp.db')
    cursor = connection.cursor()
    insert_data_query = """
         INSERT INTO student(name,email,course,cgpa) VALUES (?,?,?,?)
         """
    student_data = ("k.pragathees", "pragatheespkm2008@gmail.com","aids" ,"8.9")
    cursor.execute(insert_data_query, student_data)
    connection.commit()
    print("Table created successfully")
except sqlite3.Error as error:
     print(error)
finally:
    cursor.close()
    connection.close()