import sys
from PyQt6.QtWidgets import (
    QWidget, QLineEdit, QComboBox, QLabel,
    QVBoxLayout, QHBoxLayout, QPushButton, QApplication
)


class Mainwindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Конвертер валют")
        self.setFixedSize(400, 300)

        self.rates = {"USD": 1.0, "EUR": 0.9, "KGS": 100.0}

        self.amount_label = QLabel("Введите сумму:")
        self.amount_input = QLineEdit()
        self.amount_input.setPlaceholderText("Сумма: ...")

        self.from_currency = QComboBox()
        self.from_currency.addItems(self.rates.keys())

        self.to_currency = QComboBox()
        self.to_currency.addItems(self.rates.keys())

        self.result_label = QLabel("Результат: ")

        self.convert_btn = QPushButton("Конвертировать")
        self.clear_btn = QPushButton("Очистить")

        self.convert_btn.clicked.connect(self.convert_currency)
        self.clear_btn.clicked.connect(self.clear_fields)

        layout = QVBoxLayout()
        layout.addWidget(self.amount_label)
        layout.addWidget(self.amount_input)

        currency_layout = QHBoxLayout()
        currency_layout.addWidget(QLabel("Из валюты:"))
        currency_layout.addWidget(self.from_currency)
        currency_layout.addWidget(QLabel("В валюту:"))
        currency_layout.addWidget(self.to_currency)
        layout.addLayout(currency_layout)

        button_layout = QHBoxLayout()
        button_layout.addWidget(self.convert_btn)
        button_layout.addWidget(self.clear_btn)
        layout.addLayout(button_layout)

        layout.addWidget(self.result_label)
        self.setLayout(layout)

    def convert_currency(self):
        text = self.amount_input.text()
        if not text.replace('.', '', 1).isdigit():
            self.result_label.setText("Ошибка: введите число!")
            return
        amount = float(text)
        from_curr = self.from_currency.currentText()
        to_curr = self.to_currency.currentText()
        result = amount * (self.rates[to_curr] / self.rates[from_curr])
        self.result_label.setText(f"Результат: {result:.2f} {to_curr}")

    def clear_fields(self):
        self.amount_input.clear()
        self.result_label.setText("Результат: ")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Mainwindow()
    window.show()
    sys.exit(app.exec())
