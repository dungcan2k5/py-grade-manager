from functools import partial
from pathlib import Path

from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import QFileDialog, QMenu, QMessageBox, QPushButton, QVBoxLayout, QWidget

from api import ApiError, matches_query, normalize_text
from reports import export_grades_excel, export_grades_pdf
from .icons import svg_icon
from .table import PAGE_SIZE, TablePage
from .widgets import TITLE, confirm, form, make_check_cell, make_pill_cell

EXPORT_HEADERS = [
    "Mã SV",
    "Họ và tên",
    "Mã môn",
    "Tên môn học",
    "Điểm thi",
    "Người nhập",
    "Trạng thái",
]

SORT_PRESETS = [
    ("Mã SV (Tăng dần)", 2, Qt.AscendingOrder),
    ("Mã SV (Giảm dần)", 2, Qt.DescendingOrder),
    ("Họ và tên (A → Z)", 3, Qt.AscendingOrder),
    ("Họ và tên (Z → A)", 3, Qt.DescendingOrder),
    ("Mã môn (Tăng dần)", 4, Qt.AscendingOrder),
    ("Tên môn học (A → Z)", 5, Qt.AscendingOrder),
    ("Điểm thi (Giảm dần)", 6, Qt.DescendingOrder),
    ("Điểm thi (Tăng dần)", 6, Qt.AscendingOrder),
    ("Người nhập (A → Z)", 7, Qt.AscendingOrder),
    ("Trạng thái (Cấm thi trước)", 8, Qt.AscendingOrder),
    ("Trạng thái (Đủ ĐK trước)", 8, Qt.DescendingOrder),
]


class GradesPage(TablePage):
    def __init__(self, api, subject_id: int | str = "ALL"):
        super().__init__(api, "grades")
        self.is_admin = api.is_admin()
        self.subject_id: int | str = subject_id
        self.selected: set[int] = set()
        self._marks: list[dict] = []
        self._subjects: list[dict] = []

        self.sortable_columns = {
            2: lambda r: (r["student_id"].casefold(), r["subject_id"]),
            3: lambda r: (normalize_text(r["full_name"]), r["student_id"].casefold()),
            4: lambda r: (r["subject_id"], r["student_id"].casefold()),
            5: lambda r: (normalize_text(r["subject_name"]), r["student_id"].casefold()),
            6: lambda r: (r["mark"], r["student_id"].casefold()),
            7: lambda r: (r["last_updated_by"].casefold(), r["student_id"].casefold()),
            8: lambda r: (0 if r["is_banned"] else 1, r["student_id"].casefold()),
        }

        self.subject_combo = self.ui.subjectCombo
        self.subject_combo.currentIndexChanged.connect(self.change_subject)

        self.ui.subjectLabel.hide()
        self.subject_combo.setAccessibleName("Môn học")
        self.ui.actionsSpacerLabel.hide()
        self.ui.sortLabel.hide()
        self.ui.sortCombo.hide()
        self.ui.toolbarLayout.setStretch(2, 0)
        self.ui.hintLabel.hide()
        self.ui.subSpacer.changeSize(0, 0)
        self.search.setMinimumWidth(145)
        self.search.setPlaceholderText("Tìm sinh viên hoặc môn học")
        header = self.table.horizontalHeader()
        header.setToolTip("Nhấn để sắp xếp · Chuột phải để chọn cách sắp xếp")
        header.setContextMenuPolicy(Qt.CustomContextMenu)
        self.sort_menu = QMenu(header)
        for label, col, order in SORT_PRESETS:
            self.sort_menu.addAction(label, partial(self.set_sort, col, order))
        header.customContextMenuRequested.connect(
            lambda pos: self.sort_menu.popup(header.viewport().mapToGlobal(pos))
        )

        self.add_btn = self.ui.addButton
        self.refresh_btn = self.ui.refreshButton
        self.all_box = self.ui.selectAll
        self.all_box.setText("")
        self.all_box.setAccessibleName("Chọn tất cả trên trang này")
        self.all_box.setToolTip(self.all_box.accessibleName())
        header.setFixedHeight(40)
        self.check_holder = QWidget(header.viewport())
        layout = QVBoxLayout(self.check_holder)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.all_box, 0, Qt.AlignCenter)
        header.geometriesChanged.connect(self.position_checkbox)
        self.table.horizontalScrollBar().valueChanged.connect(self.position_checkbox)
        self.position_checkbox()

        self.add_btn.setIcon(svg_icon("plus", 15, "#FFFFFF"))
        self.add_btn.setIconSize(QSize(15, 15))
        self.refresh_btn.setProperty("variant", "secondary")
        self.refresh_btn.setText("Làm mới")
        self.export_btn = QPushButton("Xuất tệp", self.ui.cardFrame)
        self.export_btn.setObjectName("exportButton")
        self.export_btn.setEnabled(False)
        menu = QMenu(self.export_btn)
        menu.addAction("Xuất PDF", partial(self.download, "pdf"))
        menu.addAction("Xuất Excel", partial(self.download, "xlsx"))
        self.export_btn.setMenu(menu)
        self.ui.pdfButton.hide()
        self.ui.excelButton.hide()
        self.ui.actionButtons.addWidget(self.export_btn)
        self.ui.actionButtons.addWidget(self.add_btn)

        self.add_btn.clicked.connect(lambda: self.edit_grade())
        self.refresh_btn.clicked.connect(self.reload_data)
        self.all_box.clicked.connect(self.select_page)

        self.set_sort(2, Qt.AscendingOrder, refresh=False)
        self.reload_data()

    def reload_data(self):
        only_assigned = not self.is_admin
        try:
            self._subjects = self.api.list_subjects(only_assigned=only_assigned)
            self._marks = self.api.list_marks(only_assigned=only_assigned)
        except ApiError as exc:
            QMessageBox.warning(self.ui, TITLE, str(exc))
            return

        if only_assigned:
            if self._subjects:
                names = ", ".join(f"[{s['subject_id']}] {s['subject_name']}" for s in self._subjects)
                self.ui.noticeBanner.setText(f"Môn học được phân công phụ trách: {names}")
                self.add_btn.setEnabled(True)
            else:
                self.ui.noticeBanner.setText(
                    "Tài khoản chưa được phân công môn học nào. Vui lòng liên hệ Admin để được gán môn."
                )
                self.add_btn.setEnabled(False)
            self.ui.noticeBanner.show()
        else:
            self.ui.noticeBanner.hide()
            self.add_btn.setEnabled(True)

        self.subject_combo.blockSignals(True)
        try:
            current_target = self.subject_id
            self.subject_combo.clear()
            self.subject_combo.addItem("Tất cả môn học", "ALL")
            for sub in self._subjects:
                self.subject_combo.addItem(
                    f"[{sub['subject_id']}] {sub['subject_name']}",
                    sub["subject_id"],
                )
            idx = self.subject_combo.findData(current_target)
            self.subject_combo.setCurrentIndex(max(0, idx))
            self.subject_id = self.subject_combo.currentData()
        finally:
            self.subject_combo.blockSignals(False)

        valid_ids = {m["id"] for m in self._marks}
        self.selected &= valid_ids
        self.refresh()

    def change_subject(self):
        self.subject_id = self.subject_combo.currentData()
        self.selected.clear()
        self.go(0)

    def position_checkbox(self):
        header = self.table.horizontalHeader()
        self.check_holder.setGeometry(header.sectionViewportPosition(0), 0, 42, header.height())

    def filtered_rows(self) -> list[dict]:
        query = self.search.text()
        result = []
        for r in self._marks:
            if self.subject_id != "ALL" and r["subject_id"] != self.subject_id:
                continue
            if query and not matches_query(
                query,
                r["student_id"],
                r["full_name"],
                str(r["subject_id"]),
                r["subject_name"],
            ):
                continue
            result.append(r)
        return self.apply_sort(result)

    def refresh(self):
        rows = self.filtered_rows()
        self.export_btn.setEnabled(bool(rows))
        self.all_box.setEnabled(bool(rows))

        def row_style(rec: dict):
            if rec["is_banned"]:
                return ("#FEE2E2", "#991B1B", True)
            return ("#FFFFFF", "#0F172A", False)

        def custom_cell(rec: dict, col: int, _val, row_bg: str):
            if col == 8:
                border_hex = "#FCA5A5" if rec["is_banned"] else "#F1F5F9"
                if rec["is_banned"]:
                    return make_pill_cell(
                        "Cấm thi", row_bg, "#991B1B", row_bg=row_bg, border_color=border_hex
                    )
                return make_pill_cell(
                    "Đủ điều kiện", row_bg, "#166534", row_bg=row_bg, border_color=border_hex
                )
            return None

        self.show_rows(
            rows,
            cells_fn=lambda r: [
                r["student_id"],
                r["full_name"],
                str(r["subject_id"]),
                r["subject_name"],
                f"{r['mark']:.1f}",
                r["last_updated_by"],
                r["status"],
            ],
            key_fn=lambda r: r["id"],
            edit_fn=self.edit_grade,
            delete_fn=self.remove if self.is_admin else None,
            checkbox_fn=self.checkbox,
            custom_cell_fn=custom_cell,
            row_style_fn=row_style,
            center_cols={1, 2, 4, 6, 7, 8},
            stretch_cols={3, 5},
            show_actions_col=True,
        )
        self.all_box.setChecked(bool(self.visible_keys) and self.visible_keys <= self.selected)

    def checkbox(self, mark_id: int, row_bg: str):
        border_hex = "#FCA5A5" if row_bg.upper() == "#FEE2E2" else "#F1F5F9"
        return make_check_cell(
            checked=mark_id in self.selected,
            on_toggle=partial(self.select_one, mark_id),
            row_bg=row_bg,
            border_color=border_hex,
        )

    def select_page(self, checked: bool):
        if checked:
            self.selected.update(self.visible_keys)
        else:
            self.selected.difference_update(self.visible_keys)
        self.refresh()

    def select_one(self, mark_id: int, checked: bool):
        (self.selected.add if checked else self.selected.discard)(mark_id)
        self.all_box.setChecked(bool(self.visible_keys) and self.visible_keys <= self.selected)

    def edit_grade(self, mark_id: int | None = None):
        try:
            students = self.api.list_students()
            subjects = self.api.list_subjects(only_assigned=not self.is_admin)
        except ApiError as exc:
            QMessageBox.warning(self.ui, TITLE, str(exc))
            return

        if not subjects:
            msg = (
                "Bạn chưa được phân công môn học nào. Vui lòng liên hệ Admin để được gán môn."
                if not self.is_admin
                else "Cần có ít nhất 1 môn học trong cơ sở dữ liệu trước khi nhập điểm."
            )
            QMessageBox.information(self.ui, TITLE, msg)
            return
        if not students:
            QMessageBox.information(
                self.ui,
                TITLE,
                "Cần có ít nhất 1 sinh viên trong cơ sở dữ liệu trước khi nhập điểm.",
            )
            return

        student_options = {
            st["student_id"]: f"{st['student_id']} - {st['full_name']}"
            for st in students
        }
        subject_options = {
            sub["subject_id"]: f"[{sub['subject_id']}] {sub['subject_name']}"
            for sub in subjects
        }

        if mark_id is not None:
            record = next((m for m in self._marks if m["id"] == mark_id), None)
            if not record:
                return
            default_student = (student_options, record["student_id"], False)
            default_subject = (subject_options, record["subject_id"], False)
            default_mark = f"{record['mark']:.1f}"
            default_banned = record["is_banned"]
            title = "Cập nhật điểm thi"
            hint = f"Sửa điểm sinh viên {record['student_id']} — [{record['subject_id']}] {record['subject_name']}"
        else:
            default_sub = (
                self.subject_id
                if self.subject_id != "ALL" and self.subject_id in subject_options
                else next(iter(subject_options))
            )
            default_student = (student_options, None, True)
            default_subject = (subject_options, default_sub, True)
            default_mark = ""
            default_banned = False
            title = "Nhập điểm thi"
            hint = "Chọn sinh viên, môn học, nhập điểm 0 - 10 (1 chữ số thập phân) hoặc đánh dấu Cấm thi."

        saved_id = mark_id

        def submit(student_id, subject_id, raw_mark, is_banned):
            nonlocal saved_id
            if mark_id is not None:
                self.api.update_mark(mark_id, raw_mark, banned=is_banned)
            else:
                created = self.api.create_mark(student_id, subject_id, raw_mark, banned=is_banned)
                saved_id = int(created["id"])

        if form(
            self.ui,
            "grade",
            [default_student, default_subject, default_mark, default_banned],
            submit,
            title=title,
            hint=hint,
            optional_indices={2},
        ):
            self.reload_data()
            rows = self.filtered_rows()
            pos = next((i for i, r in enumerate(rows) if r["id"] == saved_id), None)
            if pos is not None:
                self.number = pos // PAGE_SIZE
                self.refresh()

    def remove(self, mark_id: int):
        if not self.is_admin:
            QMessageBox.warning(self.ui, TITLE, "Chỉ tài khoản Admin mới có quyền xóa điểm thi.")
            return
        rec = next((m for m in self._marks if m["id"] == mark_id), None)
        if not rec:
            return
        if not confirm(
            self.ui,
            f"Xóa điểm môn [{rec['subject_id']}] {rec['subject_name']} của sinh viên {rec['student_id']} ({rec['full_name']})?",
        ):
            return
        try:
            self.api.delete_mark(mark_id)
        except ApiError as exc:
            QMessageBox.warning(self.ui, TITLE, str(exc))
            return
        self.selected.discard(mark_id)
        self.reload_data()

    def download(self, ext: str):
        all_rows = self.filtered_rows()
        rows = [r for r in all_rows if not self.selected or r["id"] in self.selected]
        if not rows:
            QMessageBox.information(self.ui, TITLE, "Chưa có dữ liệu điểm thi để xuất.")
            return

        default_name = "BangDiemThi." + ext
        file_filter = "Excel (*.xlsx)" if ext == "xlsx" else "PDF (*.pdf)"
        path, _ = QFileDialog.getSaveFileName(self.ui, "Xuất bảng điểm thi", default_name, file_filter)
        if not path:
            return
        if not path.lower().endswith("." + ext):
            path += "." + ext

        table_rows = [
            [
                r["student_id"],
                r["full_name"],
                r["subject_id"],
                r["subject_name"],
                round(r["mark"], 1),
                r["last_updated_by"],
                r["status"],
            ]
            for r in rows
        ]
        subtitle = f"Phạm vi: {self.subject_combo.currentText()}  •  Tổng số bản ghi: {len(rows)}"
        try:
            if ext == "xlsx":
                export_grades_excel(path, EXPORT_HEADERS, table_rows, subtitle=subtitle)
            else:
                export_grades_pdf(path, EXPORT_HEADERS, table_rows, subtitle=subtitle)
            if not Path(path).stat().st_size:
                raise OSError("Tệp xuất ra bị trống.")
        except (OSError, ValueError) as exc:
            QMessageBox.warning(self.ui, TITLE, f"Lỗi khi xuất tệp: {exc}")
        else:
            QMessageBox.information(self.ui, TITLE, f"Đã xuất thành công {len(rows)} dòng ra:\n{path}")
