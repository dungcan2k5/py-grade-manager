from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDialog,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from api import ApiError
from .generated import FORMS
from .icons import svg_icon, svg_pixmap

TITLE = "EMS - Quản Lý Điểm Thi"


def load_ui(name: str, parent=None):
    widget = FORMS[name](parent)
    widget.setupUi(widget)
    return widget


def confirm(parent, message: str) -> bool:
    box = QMessageBox(parent)
    box.setWindowTitle(TITLE)
    box.setIcon(QMessageBox.Question)
    box.setText(message)
    yes_btn = box.addButton("Xác nhận", QMessageBox.YesRole)
    box.addButton("Hủy", QMessageBox.NoRole)
    box.setDefaultButton(yes_btn)
    box.exec()
    return box.clickedButton() is yes_btn


def make_pill_cell(
    text: str,
    pill_bg: str,
    pill_fg: str = "#FFFFFF",
    row_bg: str = "#FFFFFF",
    border_color: str = "#F1F5F9",
) -> QWidget:
    container = QWidget()
    container.setObjectName("pillContainer")
    container.setAttribute(Qt.WA_StyledBackground, True)
    container.setStyleSheet(
        f"QWidget#pillContainer {{ background-color: {row_bg}; border-bottom: 1px solid {border_color}; }}"
    )
    layout = QHBoxLayout(container)
    layout.setContentsMargins(6, 4, 6, 4)
    layout.setAlignment(Qt.AlignCenter)
    label = QLabel(text)
    label.setAlignment(Qt.AlignCenter)
    label.setStyleSheet(
        f"background-color: {pill_bg}; color: {pill_fg}; "
        "border: none; border-radius: 11px; padding: 3px 12px; font-weight: 700; font-size: 8.5pt;"
    )
    layout.addWidget(label)
    return container


def make_check_cell(checked: bool, on_toggle, row_bg: str = "#FFFFFF", border_color: str = "#F1F5F9") -> QWidget:
    wrapper = QWidget()
    wrapper.setObjectName("RowCheck")
    wrapper.setAttribute(Qt.WA_StyledBackground, True)
    wrapper.setStyleSheet(
        f"QWidget#RowCheck {{ background-color: {row_bg}; border-bottom: 1px solid {border_color}; }}"
    )
    layout = QHBoxLayout(wrapper)
    layout.setContentsMargins(0, 0, 0, 0)
    layout.setAlignment(Qt.AlignCenter)

    checkbox = QCheckBox()
    checkbox.setAccessibleName("Chọn dòng")
    checkbox.setChecked(checked)
    checkbox.toggled.connect(on_toggle)
    wrapper.checkBox = checkbox
    layout.addWidget(checkbox)
    return wrapper


def make_actions_cell(
    *,
    on_edit=None,
    on_delete=None,
    edit_tooltip: str = "Sửa",
    row_bg: str = "#FFFFFF",
    border_color: str = "#F1F5F9",
) -> QWidget:
    controls = QWidget()
    controls.setObjectName("RowActions")
    controls.setAttribute(Qt.WA_StyledBackground, True)
    controls.setStyleSheet(
        f"QWidget#RowActions {{ background-color: {row_bg}; border-bottom: 1px solid {border_color}; }}"
    )
    layout = QHBoxLayout(controls)
    layout.setSpacing(6)
    layout.setContentsMargins(6, 4, 6, 4)
    layout.setAlignment(Qt.AlignCenter)

    edit_btn = QPushButton()
    edit_btn.setCursor(Qt.PointingHandCursor)
    edit_btn.setToolTip(edit_tooltip)
    edit_btn.setProperty("variant", "icon-edit")
    edit_btn.setIcon(svg_icon("edit", 14, "#335C91"))
    edit_btn.setIconSize(QSize(14, 14))
    if on_edit:
        edit_btn.clicked.connect(on_edit)
    else:
        edit_btn.hide()
    controls.editButton = edit_btn
    layout.addWidget(edit_btn)

    delete_btn = QPushButton()
    delete_btn.setCursor(Qt.PointingHandCursor)
    delete_btn.setToolTip("Xóa")
    delete_btn.setProperty("variant", "icon-delete")
    delete_btn.setIcon(svg_icon("delete", 14, "#B42318"))
    delete_btn.setIconSize(QSize(14, 14))
    if on_delete:
        delete_btn.clicked.connect(on_delete)
    else:
        delete_btn.hide()
    controls.deleteButton = delete_btn
    layout.addWidget(delete_btn)
    return controls


def form(
    parent,
    name: str,
    values: list,
    submit,
    title: str | None = None,
    hint: str | None = None,
    extra=None,
    optional_indices: set[int] | None = None,
):
    dialog = load_ui(name, parent)
    optional_indices = optional_indices or set()

    if hasattr(dialog, "brandLogo"):
        dialog.brandLogo.setPixmap(svg_pixmap("brand", 34))

    if title:
        dialog.setWindowTitle(title)
        dialog.heading.setText(title)
        dialog.submitButton.setText(title)
    if hint is not None and hasattr(dialog, "hintLabel"):
        dialog.hintLabel.setText(hint)
    if hasattr(dialog, "hintLabel"):
        dialog.hintLabel.setVisible(bool(dialog.hintLabel.text()))

    inputs = []
    for i, value in enumerate(values):
        field = getattr(dialog, f"input{i}")
        label = getattr(dialog, f"label{i}", None)
        if value is None:
            field.hide()
            if label:
                label.hide()
            continue

        if isinstance(field, QComboBox):
            if isinstance(value, tuple):
                options, selected, enabled = value
            else:
                options, selected, enabled = value, None, True
            for key, text in options.items():
                field.addItem(text, key)
            if selected is not None:
                idx = field.findData(selected)
                if idx >= 0:
                    field.setCurrentIndex(idx)
            field.setEnabled(bool(enabled))
        elif isinstance(field, QCheckBox):
            field.setChecked(bool(value))
        elif isinstance(field, QLineEdit):
            field.setText(str(value))
        inputs.append((i, field))

    error = dialog.errorLabel

    def accept():
        error.setText("")
        collected = []
        for idx, field in inputs:
            if isinstance(field, QComboBox):
                val = field.currentData()
                if val is None and idx not in optional_indices:
                    error.setText("Vui lòng chọn đầy đủ thông tin.")
                    field.setFocus()
                    return
                collected.append(val)
            elif isinstance(field, QCheckBox):
                collected.append(field.isChecked())
            else:
                val = field.text().strip()
                if not val and idx not in optional_indices:
                    error.setText("Vui lòng điền đầy đủ các trường bắt buộc.")
                    field.setFocus()
                    return
                collected.append(val)
        try:
            submit(*collected)
        except (ValueError, PermissionError, ApiError) as exc:
            error.setText(str(exc))
            return
        dialog.accept()

    dialog.submitButton.clicked.connect(accept)
    if hasattr(dialog, "cancelButton"):
        dialog.cancelButton.clicked.connect(dialog.reject)
    if extra and hasattr(dialog, "registerButton"):
        dialog.registerButton.clicked.connect(lambda: extra(dialog))

    result = dialog.exec()
    dialog.deleteLater()
    return result


def assign_subjects_dialog(
    parent,
    lecturer_label: str,
    all_subjects: list[dict],
    assigned_ids: list[int],
    submit,
) -> bool:
    """Hộp thoại tick chọn các môn học phân công cho một giảng viên."""
    dialog = QDialog(parent)
    dialog.setWindowTitle("Phân công môn học")
    dialog.resize(460, 380)

    root = QVBoxLayout(dialog)
    root.setSpacing(12)
    root.setContentsMargins(24, 20, 24, 20)

    heading = QLabel("Phân công môn học")
    heading.setObjectName("heading")
    root.addWidget(heading)

    hint = QLabel(f"Chọn các môn học được phép nhập/sửa điểm cho: {lecturer_label}")
    hint.setObjectName("hintLabel")
    hint.setWordWrap(True)
    root.addWidget(hint)

    scroll = QScrollArea()
    scroll.setWidgetResizable(True)
    scroll.setStyleSheet("QScrollArea { border: 1px solid #E2E8F0; border-radius: 8px; background: #FFFFFF; }")
    box_widget = QWidget()
    box_widget.setStyleSheet("background: #FFFFFF;")
    box_layout = QVBoxLayout(box_widget)
    box_layout.setSpacing(10)
    box_layout.setContentsMargins(14, 12, 14, 12)

    assigned_set = {int(sid) for sid in assigned_ids}
    checkboxes: list[tuple[int, QCheckBox]] = []
    if all_subjects:
        for sub in all_subjects:
            sid = int(sub["subject_id"])
            cb = QCheckBox(f"[{sid}] {sub['subject_name']}")
            cb.setChecked(sid in assigned_set)
            box_layout.addWidget(cb)
            checkboxes.append((sid, cb))
    else:
        empty = QLabel("Chưa có môn học nào trong hệ thống.")
        empty.setObjectName("hintLabel")
        box_layout.addWidget(empty)
    box_layout.addStretch(1)
    scroll.setWidget(box_widget)
    root.addWidget(scroll, 1)

    error = QLabel("")
    error.setObjectName("errorLabel")
    error.setWordWrap(True)
    root.addWidget(error)

    btn_row = QHBoxLayout()
    btn_row.addStretch(1)
    cancel_btn = QPushButton("Hủy")
    cancel_btn.clicked.connect(dialog.reject)
    save_btn = QPushButton("Lưu phân công")
    save_btn.setProperty("variant", "primary")
    save_btn.setDefault(True)

    def accept():
        error.setText("")
        selected = [sid for sid, cb in checkboxes if cb.isChecked()]
        try:
            submit(selected)
        except (ValueError, PermissionError, ApiError) as exc:
            error.setText(str(exc))
            return
        dialog.accept()

    save_btn.clicked.connect(accept)
    btn_row.addWidget(cancel_btn)
    btn_row.addWidget(save_btn)
    root.addLayout(btn_row)

    res = dialog.exec()
    dialog.deleteLater()
    return bool(res)
