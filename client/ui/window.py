from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import QMainWindow

from .auth import login
from .catalog import CatalogPage
from .grades import GradesPage
from .icons import svg_icon, svg_pixmap
from .statistics import StatisticsPage
from .widgets import TITLE, confirm, load_ui

MENU_ITEMS = [
    ("grades", "Điểm thi"),
    ("students", "Sinh viên"),
    ("subjects", "Môn học"),
    ("reports", "Thống kê"),
    ("accounts", "Tài khoản"),
]


class Window(QMainWindow):
    def __init__(self, api):
        super().__init__()
        self.api = api
        self.setWindowTitle(TITLE)
        self.setWindowIcon(svg_icon("brand", 24))
        self.subject_id: int | str = "ALL"
        self.page = None
        self.root = None

    def login(self) -> bool:
        user_info = login(self, self.api)
        if not user_info:
            return False

        self.setup_shell()
        self.showMaximized()
        return True

    def setup_shell(self):
        full_name = self.api.full_name or self.api.username
        role_display = "Admin" if self.api.is_admin() else "Giảng viên"

        root = load_ui("window")
        self.root = root
        self.setCentralWidget(root)
        self.menu = root.menu
        self.area = root.pageContainer.layout()

        root.sidebarFrame.setFixedWidth(190)
        root.brand.setText("EMS")
        root.brandLogo.setPixmap(svg_pixmap("brand", 28))
        root.userAvatar.hide()
        root.userLabel.hide()
        root.roleLabel.hide()
        root.userCardLayout.setContentsMargins(0, 0, 0, 0)
        root.breadcrumbLabel.hide()
        root.versionLabel.hide()
        root.headerAvatar.hide()
        root.contentLayout.setContentsMargins(20, 16, 20, 12)
        root.headerLayout.setContentsMargins(20, 6, 20, 6)
        root.topHeader.setFixedHeight(56)
        root.headerUserLabel.setTextFormat(Qt.PlainText)
        root.headerUserLabel.setText(full_name)
        root.headerRoleLabel.setTextFormat(Qt.PlainText)
        root.headerRoleLabel.setText(role_display)
        root.helpButton.setToolTip(f"API: {self.api.base_url}  •  v1.0.0")

        root.logoutButton.setIcon(svg_icon("logout", 15, "#E2E8F0"))
        root.logoutButton.setIconSize(QSize(15, 15))

        for i, (icon_name, label) in enumerate(MENU_ITEMS):
            item = self.menu.item(i)
            if item:
                if icon_name == "accounts" and not self.api.is_admin():
                    label = "Tra cứu tài khoản"
                item.setText(label)
                item.setIcon(svg_icon(icon_name, 18, "#E2E8F0"))

        root.helpButton.clicked.connect(self.help)
        root.logoutButton.clicked.connect(self.logout)
        self.menu.currentRowChanged.connect(self.navigate)
        self.menu.setCurrentRow(0)

    def help(self):
        dialog = load_ui("help", self)
        dialog.closeButton.clicked.connect(dialog.accept)
        dialog.exec()
        dialog.deleteLater()

    def logout(self):
        if not confirm(self, "Đăng xuất khỏi tài khoản hiện tại?"):
            return
        self.api.logout()
        self.subject_id = "ALL"
        self.hide()
        if not self.login():
            self.close()

    def navigate(self, index: int):
        if index < 0 or index >= len(MENU_ITEMS):
            return

        if self.area.count():
            old_widget = self.area.takeAt(0).widget()
            if isinstance(self.page, (GradesPage, StatisticsPage)):
                self.subject_id = self.page.subject_id
            old_widget.hide()
            old_widget.deleteLater()

        title = self.menu.item(index).text()
        self.root.appTitle.setText("Quản lý điểm thi" if index == 0 else title)

        if index == 0:
            page = GradesPage(self.api, self.subject_id)
        elif index == 1:
            page = CatalogPage(self.api, "students")
        elif index == 2:
            page = CatalogPage(self.api, "subjects")
        elif index == 3:
            page = StatisticsPage(self.api, self.subject_id)
        else:
            page = CatalogPage(self.api, "accounts")

        self.page = page
        self.area.addWidget(page.ui)
