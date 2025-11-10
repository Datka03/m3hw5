import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QLineEdit, QPushButton, QListWidget, QMessageBox
)
from PyQt6.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("To-Do List by Geeks")
        self.resize(400, 300)

        central = QWidget()
        self.setCentralWidget(central)

        layout = QVBoxLayout(central)

        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Введите задачу...")
        layout.addWidget(self.input_field)

        self.add_btn = QPushButton("Добавить")
        layout.addWidget(self.add_btn)

        self.list_widget = QListWidget()
        layout.addWidget(self.list_widget)

        self.delete_btn = QPushButton("Удалить выбранное")
        self.delete_btn.setEnabled(False)
        layout.addWidget(self.delete_btn)

        self.add_btn.clicked.connect(self.add_task)
        self.delete_btn.clicked.connect(self.delete_task)
        self.list_widget.itemSelectionChanged.connect(self.toggle_delete)
        self.input_field.returnPressed.connect(self.add_task)

        self.input_field.setFocus()

    def add_task(self):
        text = self.input_field.text().strip()
        if text:
            self.list_widget.addItem(text)
            self.input_field.clear()
        else:
            QMessageBox.warning(self, "Ошибка", "Поле пустое")

    def delete_task(self):
        item = self.list_widget.currentItem()
        if item:
            self.list_widget.takeItem(self.list_widget.row(item))

    def toggle_delete(self):
        self.delete_btn.setEnabled(bool(self.list_widget.currentItem()))

app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec())
