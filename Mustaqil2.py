import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLineEdit, QPushButton, QMessageBox
class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QABUL BO'LIMI")
        self.setGeometry(100, 100, 650, 400)
        self.textbox = QLineEdit(self)
        self.textbox.setGeometry(50, 50, 550, 80)
        self.textbox.setPlaceholderText("Matn kiriting")
        self.button = QPushButton("BOSING BRAT!!", self)
        self.button.setGeometry(50, 180, 200, 60)
        self.button.clicked.connect(self.show_text)
    def show_text(self):
        text = self.textbox.text()
        QMessageBox.question(
            self,
            "Message",
            "You typed: " + text,
            QMessageBox.Ok
        )
app = QApplication(sys.argv)
window = Window()
window.show()
sys.exit(app.exec_())