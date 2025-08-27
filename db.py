import sqlite3
import os
from datetime import datetime


db_path = os.path.join(os.path.dirname(__file__), "database.db")


def create_table():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    create_table_query = """
    CREATE TABLE IF NOT EXISTS statistic (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        text TEXT,
        value INTEGER
    )
    """
    cursor.execute(create_table_query)
    conn.commit()
    conn.close()


def insert_initial_data():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    insert_query = "INSERT INTO statistic (text, value) VALUES (?, ?)"
    cursor.execute(insert_query, ("full_diaper", 0))
    cursor.execute(insert_query, ("diaper", 0))
    conn.commit()
    conn.close()


def diaper_increment(text: str):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    check_query = "SELECT text FROM statistic WHERE text = '{text}'"
    cursor.execute(check_query)
    result = cursor.fetchone()

    if result is not None:
        update_query = "UPDATE statistic SET value = value + 1 WHERE text = '{text}'"
        cursor.execute(update_query)
        conn.commit()
        print("Значення 'diaper' оновлено.")
    else:
        insert_initial_data()
        print("Значення 'diaper' було додано до таблиці та інкрементовано.")

    conn.close()


def clear_table():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    delete_query = "DELETE FROM statistic"
    cursor.execute(delete_query)
    reset_autoincrement_query = "DELETE FROM sqlite_sequence WHERE name='statistic'"
    cursor.execute(reset_autoincrement_query)

    conn.commit()
    conn.close()


def get_diaper_value():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    select_query = "SELECT COUNT(*) FROM statistic WHERE text = 'diaper'"
    cursor.execute(select_query)
    result = cursor.fetchone()
    conn.close()

    if result is not None:
        return result[0]
    else:
        return None


def get_full_diaper_value():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    select_query = "SELECT COUNT(*) FROM statistic WHERE text = 'full_diaper'"
    cursor.execute(select_query)
    result = cursor.fetchone()
    conn.close()

    if result is not None:
        return result[0]
    else:
        return None


def delete_row_by_id(row_id):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    delete_query = "DELETE FROM statistic WHERE id = ?"
    cursor.execute(delete_query, (row_id,))

    conn.commit()
    conn.close()


def insert_sleep_data():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    current_datetime = datetime.now()

    sleep_text = current_datetime
    insert_query = "INSERT INTO statistic (text, value) VALUES (?, ?)"
    cursor.execute(insert_query, (sleep_text, 0))

    conn.commit()
    conn.close()



