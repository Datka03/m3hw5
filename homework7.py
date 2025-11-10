import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLineEdit, QPushButton, QListWidget, QMessageBox
)


class ShoppingListApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Shopping List by Geeks")
        self.setFixedSize(400, 300)

        layout = QVBoxLayout()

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

        self.setLayout(layout)

        self.add_button.clicked.connect(self.add_item)
        self.delete_button.clicked.connect(self.delete_item)
        self.input_field.returnPressed.connect(self.add_item)
        self.list_widget.itemSelectionChanged.connect(self.toggle_delete)

    def add_item(self):
        text = self.input_field.text().strip()
        if text:
            self.list_widget.addItem(text)
            self.input_field.clear()
        else:
            QMessageBox.warning(self, "Ошибка", "Поле ввода должно быть заполненным!")

    def delete_item(self):
        item = self.list_widget.currentItem()
        if item:
            self.list_widget.takeItem(self.list_widget.row(item))

    def toggle_delete(self):
        self.delete_button.setEnabled(bool(self.list_widget.currentItem()))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ShoppingListApp()
    window.show()
    sys.exit(app.exec())
