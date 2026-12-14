import sqlite3
import traceback
import time
import json
from paths import DATA_DIR

DB_PATH = DATA_DIR / "cache.db"

def cache_db_setup():
    connect = sqlite3.connect(DB_PATH)

    try:
        cursor = connect.cursor()

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS cached_data (
                key TEXT PRIMARY KEY,
                data TEXT, 
                fetched_at REAL
            )
        ''')
    except sqlite3.Error as e:
        print(f'An error has occurred: {e}')
        traceback.print_exc()
        raise
    finally:
        connect.close()

def get_cache_data(key):
    connect = sqlite3.connect(DB_PATH)

    try:
        cursor = connect.cursor()

        cursor.execute(
            "SELECT data, fetched_at FROM cached_data WHERE key = ?",
            (key,)
        )

        row = cursor.fetchone()
        if row is None:
            return None

        data = json.loads(row[0])
        fetched_at = row[1]

        return (data, fetched_at)

    except (sqlite3.Error, ValueError) as e:
        print(f'An error has occurred: {e}')
        traceback.print_exc()
        return None
    finally:
        connect.close()

def set_cache_data(key, value):
    connect = sqlite3.connect(DB_PATH)

    try:
        cursor = connect.cursor()
        data = json.dumps(value)

        cursor.execute(
            "INSERT OR REPLACE INTO cached_data (key, data, fetched_at) VALUES (?, ?, ?)",
            (key, data, time.time())
        )
        connect.commit()
    except sqlite3.Error as e:
        print(f'An error has occurred: {e}')
        traceback.print_exc()
    finally:
        connect.close()
