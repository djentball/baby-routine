import sqlite3
import os
from db.reformat_db_out import floor_to_seconds, str_to_seconds, seconds_to_str
from formating.time_template import *

db_path = os.path.join(os.path.dirname(__file__), "database.db")


def create_text_data_table():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    create_table_query = """
    CREATE TABLE IF NOT EXISTS text_data (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        text TEXT,
        start_date DATETIME,
        end_date DATETIME,
        duration DATETIME
    )
    """
    cursor.execute(create_table_query)
    conn.commit()
    conn.close()


def drop_table():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    drop_query = f"DROP TABLE IF EXISTS text_data"
    cursor.execute(drop_query)

    conn.commit()
    conn.close()


def insert_text_data(text, start_date, end_date, duration):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    insert_query = "INSERT INTO text_data (text, start_date, end_date, duration) VALUES (?, ?, ?, ?)"
    cursor.execute(insert_query, (text, start_date, end_date, duration))

    conn.commit()
    conn.close()


def insert_start_date(text, start_date):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    insert_query = "INSERT INTO text_data (text, start_date, end_date, duration) VALUES (?, ?, NULL, NULL)"
    cursor.execute(insert_query, (text, start_date))

    conn.commit()
    last_row_id = cursor.lastrowid

    conn.close()
    return last_row_id


def update_end_date(end_date, last_id):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    update_query = "UPDATE text_data SET end_date = ? WHERE id = ?"
    cursor.execute(update_query, (end_date, last_id))
    print('updated')
    conn.commit()
    conn.close()


def delete_text_data_by_id(row_id):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    delete_query = "DELETE FROM text_data WHERE id = ?"
    cursor.execute(delete_query, (row_id,))

    conn.commit()
    conn.close()


def get_text_data_by_id(row_id):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    select_query = "SELECT text, start_date, end_date FROM text_data WHERE id = ?"
    cursor.execute(select_query, (row_id,))
    result = cursor.fetchone()

    conn.close()

    if result is not None:
        text, start_date, end_date = result
        return {
            "text": text,
            "start_date": start_date,
            "end_date": end_date
        }
    else:
        return None


def get_last_row_id():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    last_row_id = cursor.lastrowid

    conn.close()

    return last_row_id


def sleep_quantity(row_id):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("SELECT start_date, end_date FROM text_data WHERE id = ?", (row_id,))

    result = cursor.fetchone()

    if result:
        start_date, end_date = result
        end = floor_to_seconds(end_date)
        start = floor_to_seconds(start_date)
        duration = str(end - start)
        update_query = "UPDATE text_data SET duration = ? WHERE id = ?"
        cursor.execute(update_query, (duration, row_id))
        conn.commit()
        conn.close()
        return duration
    else:
        return None


def sum_sleep_quantity(days=1):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    prev_day = previous_day(days_quantity=days)
    select_query = f"SELECT duration FROM text_data WHERE end_date LIKE '{prev_day}%'"
    cursor.execute(select_query)
    durations = cursor.fetchall()

    conn.close()
    total_duration = 0
    for duration in durations:
        if duration[0]:
            total_duration += str_to_seconds(duration[0])

    return total_duration


def get_last_id():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    select_query = f"SELECT MAX(id) FROM text_data;"
    cursor.execute(select_query)
    last_id = cursor.fetchall()[0][0]

    conn.close()
    return last_id


def get_sleep_quantity(days=1):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    prev_day = previous_day(days_quantity=days)
    select_query = f"SELECT COUNT(*) FROM text_data WHERE start_date LIKE '{prev_day}%'"
    cursor.execute(select_query)
    durations = cursor.fetchall()[0][0]

    conn.close()
    return durations


def get_night_sleep(days=1):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    prev_day = previous_day(days_quantity=days)
    select_query = f"SELECT duration FROM text_data WHERE end_date LIKE '{prev_day}%'"
    cursor.execute(select_query)
    durations = cursor.fetchall()
    if durations:
        max_time = max([i[0].split(':')[0] for i in durations])
        full_time = [i[0] for i in durations if i[0].startswith(max_time)][0]
    else:
        return '0:00:00'

    conn.close()
    return full_time


def get_day_sleep(days=1, value_from_dict='sum'):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    prev_day = previous_day(days_quantity=days)
    if get_night_sleep():
        select_query = f"SELECT duration FROM text_data WHERE end_date LIKE '{prev_day}%'" \
                       f" AND duration <> '{get_night_sleep(days=days)}'"
        cursor.execute(select_query)
        durations = cursor.fetchall()
        to_array = [i[0] for i in durations]
        sum_array = sum([str_to_seconds(i) for i in to_array])
        day_sleep_dict = {'array': to_array, 'sum': sum_array}
        return day_sleep_dict.get(value_from_dict)
    else:
        alert = 'There is no sleeping time, check your date'
        print(alert)
        return alert


def get_staying_awake_time():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    last_awake_time_id = get_last_id() - 1
    current_sleep_time_id = get_last_id()
    cursor.execute(f"SELECT end_date FROM text_data WHERE id={last_awake_time_id}")
    end_sleep_time = cursor.fetchone()[0]

    cursor.execute(f"SELECT start_date FROM text_data WHERE id={current_sleep_time_id}")
    awake_time = cursor.fetchone()[0]
    if end_sleep_time and awake_time:
        difference = time_difference(end_sleep_time, awake_time, '%Y-%m-%d %H:%M:%S.%f')
        conn.close()
        return difference



