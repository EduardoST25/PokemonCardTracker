import requests

SETS_URL = "https://api.tcgdex.net/v2/en/sets"
SETS_QUERY = "?logo=not:tcgp&sort:field=releaseDate&sort:order=DESC&pagination:page=1&pagination:itemsPerPage=21"

def fetch_sets():
    set_list = []
    response = requests.get(SETS_URL+SETS_QUERY, timeout=10)
    response.raise_for_status()

    set_data = response.json()
    for set_row in set_data:
        set_info = {"id": set_row["id"], "name": set_row["name"], "total": set_row["cardCount"]["total"]}
        set_list.append(set_info)

    return set_list

def fetch_cards(set_id):
    card_list = []
    response = requests.get(SETS_URL+"/"+set_id, timeout=10)
    response.raise_for_status()

    set_card_data = response.json()
    for card_row in set_card_data["cards"]:
        card_info = {"id": card_row["id"], "localId": card_row["localId"], "name": card_row["name"], "image": card_row.get("image")}
        card_list.append(card_info)

    return card_list

