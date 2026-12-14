from PyQt6.QtWidgets import QWidget, QListWidget, QListWidgetItem, QVBoxLayout, QLabel
from PyQt6.QtCore import Qt, pyqtSignal

class SetsPage(QWidget):
    set_info = pyqtSignal(dict)

    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)

        self.list_widget = QListWidget()
        self.status = QLabel("Loading sets...")
        self.status.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.status)

        self.list_widget.itemClicked.connect(self.on_set_clicked)
        layout.addWidget(self.list_widget)

    def load_sets(self, set_list):
        self.list_widget.clear()
        self.status.hide()
        hidden_data = Qt.ItemDataRole.UserRole
        for set_dict in set_list:
            name = set_dict.get("name")
            list_item = QListWidgetItem(name)
            list_item.setData(hidden_data, set_dict)
            self.list_widget.addItem(list_item)

    def on_set_clicked(self, item):
        hidden = item.data(Qt.ItemDataRole.UserRole)
        self.set_info.emit(hidden)

    def update_card_count(self, owned_ids):
        for i in range(self.list_widget.count()):
            row = self.list_widget.item(i)
            set_dict = row.data(Qt.ItemDataRole.UserRole)
            name = set_dict.get("name")
            set_id = set_dict.get("id")
            total = set_dict.get("total")
            count = sum(local_id.startswith(set_id+"-") for local_id in owned_ids)
            row.setText(f"{name} - {count}/{total}")

    def show_status(self, status_message):
        self.status.setText(status_message)
        self.status.show()
