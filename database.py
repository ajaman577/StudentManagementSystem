import sqlite3

class DatabaseManager:
    def __init__(self, db_name="school_database.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_students_table()
        self.create_teachers_table()

    def create_students_table(self):
        query = '''
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_reg_id TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL CHECK(name <> ''),
                dob TEXT, 
                gender TEXT,
                grade_level TEXT,
                contact TEXT,
                parent_contact TEXT,
                email TEXT,
                address TEXT,
                enrollment_date DEFAULT CURRENT_DATE
            )
        '''
        self.cursor.execute(query)
        self.conn.commit()

    def create_teachers_table(self):
        query = '''
            CREATE TABLE IF NOT EXISTS teachers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                employee_id TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL CHECK (name <> ''),
                qualification TEXT,
                contact TEXT NOT NULL,
                email TEXT NOT NULL,
                faculty TEXT NOT NULL,
                address TEXT,
                hire_date DEFAULT CURRENT_DATE
            )
        '''
        self.cursor.execute(query)
        self.conn.commit()

    # --- Student Methods ---
    def add_student(self, reg_id, name, dob, gender, grade, contact, p_contact, email, address):
        query = """INSERT INTO students 
                   (student_reg_id, name, dob, gender, grade_level, contact, parent_contact, email, address) 
                   VALUES (?,?,?,?,?,?,?,?,?)"""
        self.cursor.execute(query, (reg_id, name, dob, gender, grade, contact, p_contact, email, address))
        self.conn.commit()

    def view_students(self):
        self.cursor.execute("SELECT * FROM students")
        return self.cursor.fetchall()
    
    def search_students(self, search_term):
        query = "SELECT * FROM students WHERE name LIKE ? OR student_reg_id LIKE ?"
        term = f"%{search_term}%"
        self.cursor.execute(query, (term, term))
        return self.cursor.fetchall()

    def update_student(self, student_id, updates):
        if not updates:
            return
        keys = [f"{key}=?" for key in updates.keys()]
        set_clause = ", ".join(keys)
        query = f"UPDATE students SET {set_clause} WHERE id = ?"
        values = list(updates.values())
        values.append(student_id)
        self.cursor.execute(query, values)
        self.conn.commit()
    
    def delete_student(self, student_id):
        self.cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
        self.conn.commit()

    # --- Teacher Methods ---
    def add_teacher(self, emp_id, name, qualification, contact, email, faculty, address):
        query = """INSERT INTO teachers 
                   (employee_id, name, qualification, contact, email, faculty, address) 
                   VALUES (?,?,?,?,?,?,?)"""
        self.cursor.execute(query, (emp_id, name, qualification, contact, email, faculty, address))
        self.conn.commit()

    def view_teachers(self):
        self.cursor.execute("SELECT * FROM teachers")
        return self.cursor.fetchall()

    def search_teachers(self, search_term):
        query = "SELECT * FROM teachers WHERE name LIKE ? OR employee_id LIKE ?"
        term = f"%{search_term}%"
        self.cursor.execute(query, (term, term))
        return self.cursor.fetchall()

    def delete_teacher(self, teacher_id):
        self.cursor.execute("DELETE FROM teachers WHERE id=?", (teacher_id,))
        self.conn.commit()

    def __del__(self):
        try:
            self.conn.close()
        except:
            pass