import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QVBoxLayout, QPushButton

class MyApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Мое первое GUI")
        self.setGeometry(100, 100, 400, 200)

        self.label = QLabel("Введите имя:", self)
        self.input = QLineEdit(self)
        self.btn = QPushButton("Показать приветствие", self)
        self.result = QLabel("", self)

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.input)
        layout.addWidget(self.btn)
        layout.addWidget(self.result)
        self.setLayout(layout)

        self.btn.clicked.connect(self.say_hello)
                                 
    def say_hello(self):
        name = self.input.text()
        if name:
            self.result.setText(f"Привет, {name}")
        else:
            self.result.setText(f"Введите имя")

app = QApplication(sys.argv)
window = MyApp()
window.show()
app.exec()

    
                                 



