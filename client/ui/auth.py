from PySide6.QtWidgets import QMessageBox

from api import ROLE_ADMIN, ROLE_LECTURER
from .widgets import TITLE, form


def register(parent, api, allow_role_select: bool = False) -> str | None:
    created_username = None
    role_options = (
        {ROLE_LECTURER: "Giảng viên", ROLE_ADMIN: "Admin (Quản trị viên)"}
        if allow_role_select
        else None
    )
    title = "Tạo tài khoản mới" if allow_role_select else "Đăng ký tài khoản Giảng viên"
    hint = (
        "Mật khẩu cần tối thiểu 6 ký tự."
        if allow_role_select
        else "Tài khoản đăng ký tại màn hình đăng nhập sẽ có quyền Giảng viên."
    )

    def add(*args):
        nonlocal created_username
        if allow_role_select:
            username, full_name, password, repeat, role = args
        else:
            username, full_name, password, repeat = args
            role = ROLE_LECTURER
        if password != repeat:
            raise ValueError("Mật khẩu xác nhận không khớp.")
        if allow_role_select:
            res = api.create_account(username, full_name, password, role)
        else:
            res = api.register_lecturer(username, full_name, password)
        created_username = res["username"]

    if form(parent, "register", ["", "", "", "", role_options], add, title=title, hint=hint):
        QMessageBox.information(
            parent,
            TITLE,
            f"Đã tạo tài khoản '{created_username}' thành công.",
        )
        return created_username
    return None


def login(parent, api) -> dict | None:
    user_info = None

    def verify(username, password):
        nonlocal user_info
        user_info = api.login(username, password)

    def open_register(login_dialog):
        new_user = register(login_dialog, api, allow_role_select=False)
        if new_user:
            login_dialog.input0.setText(new_user)
            login_dialog.input1.clear()
            login_dialog.input1.setFocus()
            login_dialog.errorLabel.setText("")

    form(
        parent,
        "login",
        ["", ""],
        verify,
        hint=f"Máy chủ API: {api.base_url}",
        extra=open_register,
    )
    return user_info
