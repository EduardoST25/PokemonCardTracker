from PyQt6.QtWidgets import QWidget, QListWidget, QListWidgetItem, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QLineEdit, QCheckBox
from PyQt6.QtCore import Qt, pyqtSignal

class CardsPage(QWidget):
    back = pyqtSignal()
    toggle = pyqtSignal(str, bool)

    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        btn_and_lbl_layout = QHBoxLayout()
        search_filter_layout = QHBoxLayout()

        self.list_widget = QListWidget()

        self.title_label = QLabel("Set List")
        back_button = QPushButton("Back")
        back_button.clicked.connect(self.back.emit)
        btn_and_lbl_layout.addWidget(back_button)
        btn_and_lbl_layout.addWidget(self.title_label)

        self.search_bar = QLineEdit()
        self.search_bar.setPlaceholderText("Search Pokemon NAME...")
        self.search_bar.textChanged.connect(self.apply_filters)
        search_filter_layout.addWidget(self.search_bar)

        self.missing_filter = QCheckBox("Missing Only")
        self.missing_filter.toggled.connect(self.apply_filters)
        search_filter_layout.addWidget(self.missing_filter)

        self.list_widget.itemChanged.connect(self.on_item_changed)

        layout.addLayout(btn_and_lbl_layout)
        layout.addLayout(search_filter_layout)
        layout.addWidget(self.list_widget)
        
    def load_cards(self, set_name, cards, owned):
        self.title_label.setText(set_name)
        self.list_widget.blockSignals(True)
        self.list_widget.clear()
        for card in cards:
            localId = card.get("localId")
            name = card.get("name")
            list_item = QListWidgetItem(f'{localId} - {name}')
            list_item.setData(Qt.ItemDataRole.UserRole, card)
            list_item.setFlags(list_item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
            if card.get("id") in owned:
                list_item.setCheckState(Qt.CheckState.Checked)
            else:
                list_item.setCheckState(Qt.CheckState.Unchecked)
            self.list_widget.addItem(list_item)
        self.list_widget.blockSignals(False)
        self.apply_filters()

    def on_item_changed(self, item):
        card = item.data(Qt.ItemDataRole.UserRole)
        card_id = card.get("id")
        self.toggle.emit(card_id, item.checkState() == Qt.CheckState.Checked)
        # self.apply_filters() # might keep this, don't know yet

    def apply_filters(self):
        search_text = self.search_bar.text().lower()
        missing_toggle = self.missing_filter.isChecked()
        for i in range(self.list_widget.count()):
            row = self.list_widget.item(i)
            card = row.data(Qt.ItemDataRole.UserRole)
            name = card.get("name").lower()
            search_match = name.startswith(search_text)
            missing_match = not missing_toggle or row.checkState() == Qt.CheckState.Unchecked
            show = search_match and missing_match
            row.setHidden(not show)
    
