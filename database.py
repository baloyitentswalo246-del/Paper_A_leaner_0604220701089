import sqlite3



DB_NAME = "learner.db"

STARTER_DATA = [
    ("Amina  Nkosi", "Python", 82),
    ("Benjamin van Wy", "Data", 57),
    ("Carla Molefe", "Python", 60),
    ("Dineo Sibiya", "Cloud", 0)
]

def create_table():
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
    CREATE TABLE learners (
    learner_id TEXT PRIMARY KEY,
    learner_name TEXT,
    programme TEXT,
    quiz_mark REAL,
    learner_type TEXT,
    registration_date TEXT
)

""")
        conn.commit()

def import_starter_data():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        for name, programme, quiz_mark in STARTER_DATA:
            try:
                cursor.execute("""
                INSERT INTO learners
                (learner_id, learner_name, programme, quiz_mark, learner_type, registration_date)
                VALUES (?, ?, ?, ?, ?, ?)
                """, (name,name, programme, quiz_mark, "Starter", None))
            except sqlite3.Error as e:
                print(f"Error inserting starter data: {e}")
        conn.commit()

def insert_record(name, programme, quiz_mark):
    with sqlite3.connect(DB_NAME) as conn:
        try:
            conn.execute("""
                INSERT INTO learners (name, programme, quiz_mark)
                VALUES (?, ?, ?)
            """, (name, programme, quiz_mark))
            conn.commit()
        except sqlite3.Error as e:
            conn.rollback()
            print(f"Insert failed, rolled back: {e}")

def select_records():
    with sqlite3.connect(DB_NAME) as conn:
        return conn.execute("SELECT * FROM learners").fetchall()

def update_record(record_id, new_score):
    with sqlite3.connect(DB_NAME) as conn:
        try:
            conn.execute("""
                UPDATE learners SET score = ? WHERE id = ?
            """, (new_score, record_id))
            conn.commit()
        except sqlite3.Error as e:
            conn.rollback()
            print(f"Update failed, rolled back: {e}")

def delete_record(record_id):
    with sqlite3.connect(DB_NAME) as conn:
        try:
            conn.execute("DELETE FROM learners WHERE id = ?", (record_id,))
            conn.commit()
        except sqlite3.Error as e:
            conn.rollback()
            print(f"Delete failed, rolled back: {e}")

create_table()
import_starter_data()
if __name__ == "__main__":
    print("Current learners:", select_records())
