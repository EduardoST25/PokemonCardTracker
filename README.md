# PokemonCardTracker
This is a desktop app that I made to keep track of my pokemon card collection. With this I'm able to look through the sets I'm currently collecting to see what progress I've made.

## Sets Page
<img width="959" height="539" alt="image" src="https://github.com/user-attachments/assets/aa0ba128-80a0-4ba9-8376-cd297139435c" />

## A Cards Page
<img width="958" height="539" alt="image" src="https://github.com/user-attachments/assets/0930df89-060a-4360-9d3f-3dcfa6b89d83" />


# Features
- There is a live counter for each set
- Each card has a checkbox next to it
  <img width="959" height="539" alt="image" src="https://github.com/user-attachments/assets/a216a213-ca2f-420e-88a0-48fbae6f7977" />
- There is a search bar and a MISSING ONLY filter
  <img width="956" height="535" alt="image" src="https://github.com/user-attachments/assets/b51fa424-b7e5-42fc-aa4f-8698ccbb088f" />
  <img width="959" height="539" alt="image" src="https://github.com/user-attachments/assets/1955b1cb-4d48-48c1-ae2f-8d6b16b7e392" />
- The collections are stored locally in SQLite
- Card data is received with the TCGdex API
- Sets and cards are stored locally so the app is able to run offline on old data if needed
- UI built with PyQt6

# Data
While creating the app, the data was stored locally but then moved to location outside the app.
There are 2 .db files:
- cards.db is the collection of what cards are owned
- cache.db is the cached API data which helps the app run offline

# Files
These files are in the src branch
- main.py: This is the MainWindow that connects the pages, background workers, and data layer
- sets_page.py: Sets list page
- cards_page.py: Cards page with the checkboxes, search bar, and filter
- workers.py: A generic background worker for running tasks off the UI thread
- card_data.py: Entry point for receiving data; applies cache policy
- api.py: Contains the TCGdex API requests of searching the sets and cards
- cache_db.py: cache.db storage
- collection_db.py: cards.db storage
- paths.py: Location path for .db files

