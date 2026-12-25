from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import QMainWindow

from .auth import login
from .catalog import CatalogPage
from .grades import GradesPage
from .icons import svg_icon, svg_pixmap
from .statistics import StatisticsPage
from .widgets import TITLE, confirm, load_ui

MENU_ITEMS = [
    ("grades", "Quản lý & Nhập điểm"),
    ("students", "Danh sách Sinh viên"),
    ("subjects", "Danh mục Môn học"),
    ("reports", "Thống kê & Báo cáo"),
    ("accounts", "Quản lý Tài khoản"),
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

        root.brandLogo.setPixmap(svg_pixmap("brand", 34))
        root.userAvatar.setPixmap(svg_pixmap("avatar_dark", 34))
        root.headerAvatar.setPixmap(svg_pixmap("avatar", 32))

        root.userLabel.setTextFormat(Qt.PlainText)
        root.userLabel.setText(full_name)
        root.roleLabel.setTextFormat(Qt.PlainText)
        root.roleLabel.setText(f"[{role_display}]")

        root.headerUserLabel.setTextFormat(Qt.PlainText)
        root.headerUserLabel.setText(full_name)
        root.headerRoleLabel.setTextFormat(Qt.PlainText)
        root.headerRoleLabel.setText(role_display)
        root.versionLabel.setText(f"API: {self.api.base_url}  •  v1.0.0")

        root.helpButton.setIcon(svg_icon("help", 15, "#334155"))
        root.helpButton.setIconSize(QSize(15, 15))
        root.logoutButton.setIcon(svg_icon("logout", 15, "#E2E8F0"))
        root.logoutButton.setIconSize(QSize(15, 15))

        for i, (icon_name, _) in enumerate(MENU_ITEMS):
            item = self.menu.item(i)
            if item:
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

        _, title = MENU_ITEMS[index]
        self.root.breadcrumbLabel.setText(
            f'<span style="color:#2563EB; font-weight:600;">Trang chủ</span>'
            f' &nbsp;›&nbsp; <span style="color:#0F172A; font-weight:700;">{title}</span>'
        )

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
