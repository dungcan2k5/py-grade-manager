from PySide6.QtWidgets import QMessageBox

from .widgets import TITLE, form


def register(parent, db):
    def add(login, name, password, repeat):
        if password != repeat:
            raise ValueError("Mật khẩu xác nhận không khớp.")
        db.register(login, name, password)

    if form(parent, "register", [""] * 4, add):
        QMessageBox.information(parent, TITLE, "Đã tạo tài khoản cho phiên này.")
        return True
    return False


def login(parent, db):
    user = None

    def verify(key, password):
        nonlocal user
        db.login(key, password)
        user = key

    form(parent, "login", ["", ""], verify, extra=lambda: register(parent, db))
    return user
