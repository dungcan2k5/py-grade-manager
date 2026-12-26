from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import QMessageBox

from api import ROLE_ADMIN, ApiError, matches_query, normalize_text
from .auth import register
from .icons import svg_icon
from .table import TablePage
from .widgets import TITLE, assign_subjects_dialog, confirm, form, make_pill_cell


class CatalogPage(TablePage):
    """Trang quản lý Sinh viên, Môn học và Tài khoản (chỉ Admin mới được tạo/sửa/xóa)."""

    def __init__(self, api, kind: str):
        super().__init__(api, kind)
        self.kind = kind
        self.is_admin = api.is_admin()
        self._records: list[dict] = []

        if kind == "students":
            self.sortable_columns = {
                1: lambda r: r["student_id"].casefold(),
                2: lambda r: (normalize_text(r["full_name"]), r["student_id"].casefold()),
                3: lambda r: (r["mark_count"], r["student_id"].casefold()),
            }
        elif kind == "subjects":
            self.sortable_columns = {
                1: lambda r: r["subject_id"],
                2: lambda r: (normalize_text(r["subject_name"]), r["subject_id"]),
                3: lambda r: (r["mark_count"], r["subject_id"]),
            }
        else:
            self.sortable_columns = {
                1: lambda r: r["username"].casefold(),
                2: lambda r: (normalize_text(r["full_name"]), r["username"].casefold()),
                3: lambda r: (0 if r["role"].strip().lower() == ROLE_ADMIN else 1, r["username"].casefold()),
                4: lambda r: (normalize_text(self._assigned_text(r)), r["username"].casefold()),
            }

        self.ui.addButton.setIcon(svg_icon("plus", 15, "#FFFFFF"))
        self.ui.addButton.setIconSize(QSize(15, 15))
        if self.is_admin:
            self.ui.noticeBanner.hide()
            self.ui.addButton.show()
            if kind == "accounts":
                self.ui.addButton.clicked.connect(self.create_account)
            else:
                self.ui.addButton.clicked.connect(lambda: self.edit_item(None))
        else:
            self.ui.noticeBanner.show()
            self.ui.addButton.hide()
            if hasattr(self.ui, "addSpacerLabel"):
                self.ui.addSpacerLabel.hide()

        self.set_sort(1, Qt.AscendingOrder, refresh=False)
        self.reload_data()

    def reload_data(self):
        try:
            if self.kind == "students":
                self._records = self.api.list_students()
            elif self.kind == "subjects":
                self._records = self.api.list_subjects()
            else:
                self._records = self.api.list_accounts()
        except ApiError as exc:
            QMessageBox.warning(self.ui, TITLE, str(exc))
            return
        self.refresh()

    def _filtered_records(self) -> list[dict]:
        query = self.search.text().strip()
        if not query:
            return self.apply_sort(self._records)

        result = []
        for r in self._records:
            if self.kind == "students":
                if matches_query(query, r["student_id"], r["full_name"]):
                    result.append(r)
            elif self.kind == "subjects":
                if matches_query(query, str(r["subject_id"]), r["subject_name"]):
                    result.append(r)
            else:
                if matches_query(
                    query, r["username"], r["full_name"], r["role"], self._assigned_text(r)
                ):
                    result.append(r)
        return self.apply_sort(result)

    @staticmethod
    def _assigned_text(rec: dict) -> str:
        if rec.get("role", "").strip().lower() == ROLE_ADMIN:
            return "Tất cả môn học"
        names = rec.get("subject_names") or []
        return ", ".join(names) if names else "Chưa phân công"

    def refresh(self):
        records = self._filtered_records()

        if self.kind == "students":
            self.show_rows(
                records,
                cells_fn=lambda r: [r["student_id"], r["full_name"], r["mark_count"]],
                key_fn=lambda r: r["student_id"],
                edit_fn=self.edit_item if self.is_admin else None,
                delete_fn=self.remove if self.is_admin else None,
                center_cols={0, 1, 3},
                stretch_cols={2},
                show_actions_col=self.is_admin,
            )
        elif self.kind == "subjects":
            self.show_rows(
                records,
                cells_fn=lambda r: [r["subject_id"], r["subject_name"], r["mark_count"]],
                key_fn=lambda r: r["subject_id"],
                edit_fn=self.edit_item if self.is_admin else None,
                delete_fn=self.remove if self.is_admin else None,
                center_cols={0, 1, 3},
                stretch_cols={2},
                show_actions_col=self.is_admin,
            )
        else:
            def custom_role_cell(rec, col, _val, row_bg):
                if col == 3:
                    is_adm = rec["role"].strip().lower() == ROLE_ADMIN
                    return make_pill_cell(
                        "Admin" if is_adm else "Giảng viên",
                        "#2563EB" if is_adm else "#475569",
                        "#FFFFFF",
                        row_bg=row_bg,
                    )
                return None

            self.show_rows(
                records,
                cells_fn=lambda r: [r["username"], r["full_name"], r["role"], self._assigned_text(r)],
                key_fn=lambda r: r["username"],
                edit_fn=self.assign_subjects if self.is_admin else None,
                delete_fn=self.remove if self.is_admin else None,
                can_edit_fn=lambda r: r["role"].strip().lower() != ROLE_ADMIN,
                can_delete_fn=lambda r: r["username"] != self.api.username,
                edit_tooltip="Phân công môn học",
                custom_cell_fn=custom_role_cell,
                center_cols={0, 1, 3},
                stretch_cols={2, 4},
                show_actions_col=self.is_admin,
            )

    def assign_subjects(self, username: str):
        if not self.is_admin:
            QMessageBox.warning(self.ui, TITLE, "Chỉ Admin mới có quyền phân công môn học.")
            return
        rec = next((r for r in self._records if r["username"] == username), None)
        if not rec:
            return
        try:
            all_subjects = self.api.list_subjects()
            assigned_ids = self.api.get_assigned_subjects(username)
        except ApiError as exc:
            QMessageBox.warning(self.ui, TITLE, str(exc))
            return

        label = f"{rec['full_name']} ({username})"

        def submit(selected_ids: list[int]):
            self.api.set_assigned_subjects(username, selected_ids)

        if assign_subjects_dialog(self.ui, label, all_subjects, assigned_ids, submit):
            self.reload_data()

    def create_account(self):
        if not self.is_admin:
            QMessageBox.warning(self.ui, TITLE, "Chỉ Admin mới có quyền tạo tài khoản trong quản trị.")
            return
        if register(self.ui, self.api, allow_role_select=True):
            self.reload_data()

    def edit_item(self, key=None):
        if not self.is_admin:
            QMessageBox.warning(self.ui, TITLE, "Chỉ tài khoản Admin mới có quyền thêm hoặc sửa dữ liệu này.")
            return

        if self.kind == "students":
            existing = next((r for r in self._records if r["student_id"] == key), None)
            values = [None, existing["full_name"]] if existing else ["", ""]
            title = f"Cập nhật sinh viên {key}" if existing else "Thêm sinh viên mới"

            def submit(*args):
                if existing:
                    self.api.update_student(key, args[0])
                else:
                    self.api.create_student(args[0], args[1])

            if form(self.ui, "student", values, submit, title=title):
                self.search.clear()
                self.reload_data()

        elif self.kind == "subjects":
            existing = next((r for r in self._records if r["subject_id"] == key), None)
            values = [existing["subject_name"]] if existing else [""]
            title = f"Cập nhật môn học #{key}" if existing else "Thêm môn học mới"
            hint = (
                f"Đang chỉnh sửa môn học có mã #{key}"
                if existing
                else "Mã môn học sẽ được cơ sở dữ liệu tự động cấp phát."
            )

            def submit(subject_name):
                if existing:
                    self.api.update_subject(int(key), subject_name)
                else:
                    self.api.create_subject(subject_name)

            if form(self.ui, "subject", values, submit, title=title, hint=hint):
                self.search.clear()
                self.reload_data()

    def remove(self, key):
        if not self.is_admin:
            QMessageBox.warning(self.ui, TITLE, "Chỉ tài khoản Admin mới có quyền xóa dữ liệu này.")
            return

        label_map = {
            "students": f"sinh viên {key}",
            "subjects": f"môn học #{key}",
            "accounts": f"tài khoản {key}",
        }
        if not confirm(self.ui, f"Xác nhận xóa {label_map[self.kind]}?"):
            return

        try:
            if self.kind == "students":
                self.api.delete_student(str(key))
            elif self.kind == "subjects":
                self.api.delete_subject(int(key))
            else:
                self.api.delete_account(str(key))
        except ApiError as exc:
            QMessageBox.warning(self.ui, TITLE, str(exc))
            return
        self.reload_data()
