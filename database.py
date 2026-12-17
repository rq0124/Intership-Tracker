import sqlite3

connection = sqlite3.connect("internships.db")

cursor = connection.cursor()

cursor.execute("""
            Create TABLE IF NOT EXISTS internships (
               id INTEGER PRIMARY KEY AUTOINCREMENT, 
               company TEXT, 
               position TEXT, 
               location TEXT, 
               status TEXT,
               date_applied DATE,
               description TEXT)
               """)

cursor.execute("""
            INSERT INTO internships
               (company, position, location, status, date_applied, description)
               VALUES ("Google", "Software Engineer Intern", "Mountain View, CA", "Applied", "2026-12-16", "MAKING SOME STUFF!!!")
""")


connection.commit()
connection.close()