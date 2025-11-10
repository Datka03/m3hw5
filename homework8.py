import sys
import sqlite3
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLineEdit, QPushButton, QListWidget, QMessageBox
)


DB = "Shopping_List.db"


class MyShopList(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Shopping List by Geeks")
        self.resize(400, 300)

        self.conn = sqlite3.connect(DB)
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS Shopping_List (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT
            )
        """)

        central = QWidget()
        self.setCentralWidget(central)

        layout = QVBoxLayout()
        central.setLayout(layout)

        top = QHBoxLayout()
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Введите товар...")
        top.addWidget(self.input_field)

        self.add_button = QPushButton("Добавить")
        top.addWidget(self.add_button)

        layout.addLayout(top)

        self.list_widget = QListWidget()
        layout.addWidget(self.list_widget)

        self.delete_button = QPushButton("Удалить выбранное")
        self.delete_button.setEnabled(False)
        layout.addWidget(self.delete_button)

        self.add_button.clicked.connect(self.add_item)
        self.delete_button.clicked.connect(self.delete_item)
        self.list_widget.itemSelectionChanged.connect(self.toggle_delete)
        self.input_field.returnPressed.connect(self.add_item)

        self.load_items()

    def load_items(self):
        self.list_widget.clear()
        items = self.conn.execute("SELECT id, name FROM Shopping_List").fetchall()
        for item in items:
            self.list_widget.addItem(f"{item[0]}. {item[1]}")

    def add_item(self):
        text = self.input_field.text().strip()
        if text:
            self.conn.execute("INSERT INTO Shopping_List (name) VALUES (?)", (text,))
            self.conn.commit()
            self.input_field.clear()
            self.load_items()
        else:
            QMessageBox.warning(self, "Ошибка", "Поле ввода не должно быть пустым!")

    def delete_item(self):
        item = self.list_widget.currentItem()
        if item:
            item_text = item.text()
            item_id = int(item_text.split(".")[0])
            self.conn.execute("DELETE FROM Shopping_List WHERE id=?", (item_id,))
            self.conn.commit()
            self.load_items()

    def toggle_delete(self):
        self.delete_button.setEnabled(bool(self.list_widget.currentItem()))


app = QApplication(sys.argv)
window = MyShopList()
window.show()
sys.exit(app.exec())
