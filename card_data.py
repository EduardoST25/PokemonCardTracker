import api
import time
import requests
import traceback
import cache_db

CARDS_TIME = 7 * 24 * 60 * 60
SETS_TIME = 24 * 60 * 60

def get_sets():
    key = "sets"
    cached = cache_db.get_cache_data(key)
    if cached:
        age = time.time() - cached[1]
        if age < SETS_TIME:
            return cached[0]

    try:
        set_list = api.fetch_sets()
        cache_db.set_cache_data(key, set_list)
        return set_list
    except requests.exceptions.RequestException as e:
        print(f'An error has occurred: {e}')
        if cached:
            return cached[0]
        else:
            traceback.print_exc()
            raise

def get_cards(set_id):
    key = f'cards:{set_id}'
    cached = cache_db.get_cache_data(key)
    if cached:
        age = time.time() - cached[1]
        if age < CARDS_TIME:
            return cached[0]

    try:
        card_list = api.fetch_cards(set_id)
        cache_db.set_cache_data(key, card_list)
        return card_list
    except requests.exceptions.RequestException as e:
        print(f'An error has occurred: {e}')
        if cached:
            return cached[0]
        else:
            traceback.print_exc()
            raise

