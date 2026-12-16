# PokemonCardTracker
This is a desktop app that I made to keep track of my pokemon card collection. With this I'm able to look through the sets I'm currently collecting to see what progress I've made.

# Features
- There is a live counter for each set
- Each card has a checkbox next to it
- There is a search bar and a MISSING ONLY filter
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

