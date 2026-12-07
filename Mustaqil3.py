import sys
from PyQt5.QtWidgets import (QApplication,QLabel,QWidget,QLineEdit,QPushButton,QMessageBox,)
app = QApplication(sys.argv)
oyna = QWidget()
oyna.setWindowTitle("Parol")
oyna.resize(400, 450)
username = QLineEdit(oyna)
username.move(10, 30)
username.resize(150, 30)
username.setPlaceholderText("Username:")
password = QLineEdit(oyna)
password.move(10, 70)
password.resize(150, 30)
password.setPlaceholderText("Password:")
name = QLineEdit(oyna)
name.move(10, 110)
name.resize(150, 30)
name.setPlaceholderText("Name:")
number = QLineEdit(oyna)
number.move(10, 150)
number.resize(150, 30)
number.setPlaceholderText("Phone Number:")
email = QLineEdit(oyna)
email.move(10, 150)
email.resize(150, 30)
email.setPlaceholderText("Gmail:")
def valid_username():
    login = username.text()
    if len(login) == 0:
        QMessageBox().warning(
            oyna, "Warning", "user name maydoni bo'sh qolgan"
        )
        return False
    return True
def valid_password():
    parol = password.text()
    if len(parol) == 0:
        QMessageBox().warning(
            oyna, "Warning", "password maydoni bo'sh qolgan"
        )
        return False
    return True
def check():
    if valid_password() and valid_username():
        if password.text() == "admin" and username.text() == "admin":
            QMessageBox().about(oyna, "admin", "Hush kelibsiz")
        else:
            QMessageBox().warning(
                oyna, "warning", "Login yoki parol Xato!"
            )
btn = QPushButton("Login", oyna)
btn.move(10, 200)
btn.resize(150, 30)
btn.clicked.connect(check)
oyna.show()
sys.exit(app.exec_())

