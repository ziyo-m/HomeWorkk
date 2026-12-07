import sys
from PyQt5.QtWidgets import QApplication, QLabel, QWidget, QLineEdit, QPushButton

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("Parol")
oyna.resize(400, 180)

parol = "12345"
urinishlar = 3

username = QLineEdit(oyna)
username.move(10, 10)
username.resize(200, 30)
username.setPlaceholderText("Foydalanuvchi ismi")

password = QLineEdit(oyna)
password.move(10, 50)
password.resize(200, 30)
password.setPlaceholderText("Parolni kiriting")
password.setEchoMode(QLineEdit.Password)

status = QLabel(oyna)
status.move(10, 120)
status.resize(350, 40)

btn = QPushButton("Login", oyna)
btn.move(10, 90)

def login():
    global urinishlar

    if password.text() == parol:
        status.setText("Xush kelibsiz!")
        btn.setEnabled(False)
    else:
        urinishlar -= 1
        if urinishlar > 0:
            status.setText(f"Noto‘g‘ri parol. {urinishlar} ta urinish qoldi.")
        else:
            status.setText("Urinishlar tugadi.")
            btn.setEnabled(False)

btn.clicked.connect(login)

oyna.show()
sys.exit(app.exec_())