import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QStackedWidget, QMessageBox
from PyQt6.QtCore import QThreadPool
from sets_page import SetsPage
from cards_page import CardsPage
import card_data
import collection_db
import cache_db
from workers import Worker

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Pokemon Card Tracker")
        self.resize(512, 400)
        self.set_id = None

        self.stack = QStackedWidget() 

        self.owned_ids = collection_db.card_db_load()

        self.set_page = SetsPage()
        worker = Worker(card_data.get_sets)
        worker.signals.result.connect(self.on_sets_loaded)
        worker.signals.error.connect(self.set_error_message)
        QThreadPool.globalInstance().start(worker)
        self.set_page.set_info.connect(self.on_set_selected)

        self.card_page = CardsPage()
        self.card_page.back.connect(self.progress_update)
        self.card_page.toggle.connect(self.owned_updated)

        self.stack.addWidget(self.set_page)
        self.stack.addWidget(self.card_page)

        self.setCentralWidget(self.stack)

    def on_set_selected(self, set_data):
        set_name = set_data["name"]
        self.set_id = set_data["id"]
        self.card_page.load_cards(f"{set_name} - loading...", [], self.owned_ids)
        self.stack.setCurrentWidget(self.card_page)
        worker = Worker(card_data.get_cards, self.set_id)
        worker.signals.result.connect(lambda cards: self.on_cards_loaded(set_data, cards))
        worker.signals.error.connect(lambda message: self.card_error_message(set_data, message))
        QThreadPool.globalInstance().start(worker)

    def owned_updated(self, card_id, checked):
        if checked:
            self.owned_ids.add(card_id)
        else:
            self.owned_ids.discard(card_id)
        collection_db.card_db_save(card_id, checked)

    def progress_update(self):
        self.stack.setCurrentWidget(self.set_page)
        self.set_page.update_card_count(self.owned_ids)
        self.set_id = None

    def on_sets_loaded(self, set_list):
        self.set_page.load_sets(set_list)
        self.set_page.update_card_count(self.owned_ids)

    def on_cards_loaded(self, set_data, cards):
        if set_data["id"] != self.set_id:
            return
        set_name = set_data["name"]
        self.card_page.load_cards(set_name, cards, self.owned_ids)

    def set_error_message(self, message):
        QMessageBox.warning(self, "Can't load sets", message)
        self.set_page.show_status("Unable to load sets")

    def card_error_message(self, set_data, message):
        if set_data["id"] != self.set_id:
            return
        QMessageBox.warning(self, "Couldn't load cards", message)
        self.stack.setCurrentWidget(self.set_page)


if __name__ == "__main__":
    collection_db.card_db_setup()
    cache_db.cache_db_setup()
    
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())
