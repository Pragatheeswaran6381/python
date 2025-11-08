import sqlite3

try:
    connection = sqlite3.connect("k.pragathees_db.db")
    cursor = connection.cursor()
    filter_query = "SELECT name, email, course, cgpa FROM student where course = ?"
    filter_value = ('mca',)
    cursor.execute(filter_query, filter_value)
    results = cursor.fetchall()
    for row in results:
        print(row)
except sqlite3.Error as error:
    print(error)
finally:
    cursor.close()
    connection.close()