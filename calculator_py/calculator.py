from PyQt5.QtWidgets import QApplication, QWidget, QGridLayout, QPushButton, QLabel, QVBoxLayout
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
import sys


class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Калькулятор Eleven SDC-554 S")
        self.setStyleSheet(self.load_style())
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        self.display = QLabel("0")
        self.display.setObjectName("display")
        self.display.setAlignment(Qt.AlignRight)
        self.display.setFont(QFont("Segoe UI", 28))

        layout.addWidget(self.display)

        grid = QGridLayout()
        layout.addLayout(grid)

        buttons = [
            ("C", self.clear_display, "action"),
            ("←", self.backspace, "action"),
            ("(", lambda: self.append("("), "action"),
            (")", lambda: self.append(")"), "action"),
            ("±", self.toggle_sign, "action"),

            ("7", lambda: self.append("7"), "digit"),
            ("8", lambda: self.append("8"), "digit"),
            ("9", lambda: self.append("9"), "digit"),
            ("÷", lambda: self.append("/"), "action"),
            ("%", self.percent, "action"),

            ("4", lambda: self.append("4"), "digit"),
            ("5", lambda: self.append("5"), "digit"),
            ("6", lambda: self.append("6"), "digit"),
            ("×", lambda: self.append("*"), "action"),
            ("√", lambda: self.append("sqrt("), "action"),

            ("1", lambda: self.append("1"), "digit"),
            ("2", lambda: self.append("2"), "digit"),
            ("3", lambda: self.append("3"), "digit"),
            ("−", lambda: self.append("-"), "action"),
            (".", lambda: self.append("."), "action"),

            ("0", lambda: self.append("0"), "digit"),
            ("=", self.calculate, "equals"),
            ("x²", self.square, "action"),
            ("1/x", self.reciprocal, "action"),
            ("+", lambda: self.append("+"), "action"),

            ("xʸ", lambda: self.append("**"), "action"),
        ]

        row, col = 0, 0
        for text, func, btype in buttons:
            btn = QPushButton(text)
            btn.clicked.connect(func)
            btn.setProperty("type", btype)
            if btype == "equals":
                btn.setObjectName("equals")
            grid.addWidget(btn, row, col)
            col += 1
            if col > 4:
                col = 0
                row += 1

        self.setLayout(layout)


    def append(self, value):
        current = self.display.text()
        if current == "0":
            self.display.setText(value)
        else:
            self.display.setText(current + value)

    def clear_display(self):
        self.display.setText("0")

    def backspace(self):
        text = self.display.text()[:-1]
        self.display.setText(text if text else "0")

    def toggle_sign(self):
        try:
            value = eval(self.display.text())
            self.display.setText(str(-value))
        except:
            self.display.setText("Ошибка")

    def square(self):
        try:
            value = eval(self.display.text())
            self.display.setText(str(value * value))
        except:
            self.display.setText("Ошибка")

    def reciprocal(self):
        try:
            value = eval(self.display.text())
            if value == 0:
                self.display.setText("Ошибка")
            else:
                self.display.setText(str(1 / value))
        except:
            self.display.setText("Ошибка")

    def percent(self):
        try:
            value = eval(self.display.text())
            self.display.setText(str(value / 100))
        except:
            self.display.setText("Ошибка")

    def calculate(self):
        try:
            expression = self.display.text().replace("sqrt", "(__import__('math').sqrt)")
            self.display.setText(str(eval(expression)))
        except:
            self.display.setText("Ошибка")


    def load_style(self):
        return """
        QWidget {
            background-color: #1a1a1a;
            font-family: 'Segoe UI';
        }

        #display {
            background-color: #fff;
            color: #000;
            padding: 15px;
            font-size: 28px;
            border-radius: 6px;
            margin-bottom: 15px;
        }

        QPushButton {
            padding: 15px;
            font-size: 18px;
            border: none;
            border-radius: 6px;
            margin: 3px;
            transition: background-color 0.3s;
        }

        QPushButton[type="digit"] {
            background-color: #ccc;
            color: #000;
        }

        QPushButton[type="action"] {
            background-color: #444;
            color: #fff;
        }

        QPushButton#equals {
            background-color: #00ffcc;
            color: #000;
        }

        QPushButton#equals:hover {
            background-color: #00ccaa;
        }
        """


app = QApplication(sys.argv)
window = Calculator()
window.show()
sys.exit(app.exec_())
