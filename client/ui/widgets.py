from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QWidget,
)

from api import ApiError
from .generated import FORMS
from .icons import svg_pixmap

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
