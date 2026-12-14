import sqlite3
import traceback
from paths import DATA_DIR

DB_PATH = DATA_DIR / "cards.db"

def card_db_setup():
    connect = sqlite3.connect(DB_PATH)

    try:
        cursor = connect.cursor()

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS owned_cards (
                id TEXT PRIMARY KEY
            )
        ''')
    except sqlite3.Error as e:
        print(f'An error has occurred: {e}')
        traceback.print_exc()
        raise
    finally:
        if connect:
            connect.close()
    
def card_db_save(card_id, checked):
    connect = sqlite3.connect(DB_PATH)

    try:
        cursor = connect.cursor()

        if checked:
            cursor.execute(
                "INSERT OR IGNORE INTO owned_cards (id) VALUES (?)",
                (card_id,)
            )
            connect.commit()
        else:
            cursor.execute(
                "DELETE FROM owned_cards WHERE id = ?",
                (card_id,)
            )
            connect.commit()
    except sqlite3.Error as e:
        print(f'An error has occurred: {e}')
        traceback.print_exc()
        raise
    finally:
        if connect:
            connect.close()
        
def card_db_load():
    connect = sqlite3.connect(DB_PATH)

    try:
        cursor = connect.cursor()

        cursor.execute("SELECT id FROM owned_cards")

        rows = cursor.fetchall()

        owned_card_ids = {row[0] for row in rows}
        return owned_card_ids
    except sqlite3.Error as e:
        print(f'An error has occurred: {e}')
        traceback.print_exc()
        raise
    finally:
        if connect:
            connect.close()


