from PySide6.QtCore import Qt
from PySide6.QtWidgets import QMainWindow

from .auth import login
from .catalog import CatalogPage
from .grades import GradesPage
from .widgets import TITLE, confirm, load_ui


class Window(QMainWindow):
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.setWindowTitle(TITLE)
        self.session = None

    def login(self):
        self.user = login(self, self.db)
        if not self.user:
            return False
        root = load_ui("window")
        self.setCentralWidget(root)
        self.menu = root.menu
        self.area = root.pageContainer.layout()
        root.userLabel.setTextFormat(Qt.PlainText)
        root.userLabel.setText(self.db.users[self.user][0])
        root.helpButton.clicked.connect(self.help)
        root.logoutButton.clicked.connect(self.logout)
        self.menu.currentRowChanged.connect(self.navigate)
        self.menu.setCurrentRow(0)
        self.showMaximized()
        return True

    def help(self):
        dialog = load_ui("help", self)
        dialog.closeButton.clicked.connect(dialog.accept)
        dialog.exec()
        dialog.deleteLater()

    def logout(self):
        if not confirm(self, "Bỏ các thay đổi điểm chưa lưu và đăng xuất?" if self.db.has_changes()
                            else "Đăng xuất tài khoản hiện tại?"):
            return
        self.db.discard_changes()
        self.user = None
        self.hide()
        if not self.login():
            self.close()

    def navigate(self, index):
        if index < 0:
            return
        if self.area.count():
            old_page = self.area.takeAt(0).widget()
            if isinstance(self.page, GradesPage):
                self.session = self.page.session
            old_page.hide()
            old_page.deleteLater()

        if index in (0, 4):
            page = GradesPage(self.db, self.user, self.session, statistics=index == 4)
        else:
            page = CatalogPage(self.db, index)
        self.page = page
        self.area.addWidget(page.ui)
