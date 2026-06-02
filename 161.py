import sys
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
class CurrencyConverter(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Конвертер валют")
        self.setGeometry(400, 300, 400, 350)
        self.setFixedSize(400, 350)
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        layout.setSpacing(15)
        title = QLabel("КОНВЕРТЕР ВАЛЮТ")
        title.setFont(QFont("Arial", 16, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        layout.addWidget(QLabel("Из валюты:"))
        self.from_currency = QComboBox()
        self.from_currency.addItems(["USD", "EUR", "RUB", "GBP"])
        layout.addWidget(self.from_currency)
        layout.addWidget(QLabel("Сумма:"))
        self.amount = QLineEdit()
        self.amount.setText("100")
        layout.addWidget(self.amount)
        layout.addWidget(QLabel("В валюту:"))
        self.to_currency = QComboBox()
        self.to_currency.addItems(["USD", "EUR", "RUB", "GBP"])
        layout.addWidget(self.to_currency)
        self.convert_btn = QPushButton("КОНВЕРТИРОВАТЬ")
        self.convert_btn.clicked.connect(self.convert)
        layout.addWidget(self.convert_btn)
        self.result = QLabel("Результат: ---")
        self.result.setFont(QFont("Arial", 12))
        self.result.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.result)
        self.status = QLabel("Готов")
        self.status.setStyleSheet("color: gray")
        layout.addWidget(self.status)
        self.rates = {"USD": 1.0,"EUR": 0.92,"RUB": 90.0,"GBP": 0.79}
    def convert(self):
        try:
            from_cur = self.from_currency.currentText()
            to_cur = self.to_currency.currentText()
            amount = float(self.amount.text())
            if from_cur == "USD":
                result = amount * self.rates[to_cur]
            elif to_cur == "USD":
                result = amount / self.rates[from_cur]
            else:
                in_usd = amount / self.rates[from_cur]
                result = in_usd * self.rates[to_cur]
            self.result.setText(f"{amount:.2f} {from_cur} = {result:.2f} {to_cur}")
            self.status.setText("Конвертация выполнена")
        except ValueError:
            self.result.setText("Ошибка! Введите число")
            self.status.setText("Ошибка")