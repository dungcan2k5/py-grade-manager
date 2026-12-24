from PySide6.QtWidgets import QComboBox, QMessageBox

from .generated import FORMS


def load_ui(name, parent=None):
    widget = FORMS[name](parent)
    widget.setupUi(widget)
    return widget


TITLE = "Quản lý điểm thi"


def confirm(parent, message):
    return QMessageBox.question(parent, TITLE, message) == QMessageBox.Yes


def form(parent, name, values, submit, title=None, hint=None, extra=None):
    dialog = load_ui(name, parent)
    if title:
        dialog.setWindowTitle(title)
        dialog.heading.setText(title)
        dialog.submitButton.setText(title)
    if hint is not None:
        dialog.hintLabel.setText(hint)
    dialog.hintLabel.setVisible(bool(dialog.hintLabel.text()))

    inputs = []
    for i, value in enumerate(values):
        field = getattr(dialog, f"input{i}")
        if isinstance(field, QComboBox):
            for key, text in value.items():
                field.addItem(text, key)
        elif value is None:
            # Mã bản ghi không thay đổi khi sửa danh mục.
            field.hide()
            getattr(dialog, f"label{i}").hide()
            continue
        else:
            field.setText(value)
        inputs.append(field)
    error = dialog.errorLabel

    def accept():
        values = []
        for field in inputs:
            value = field.currentData() if isinstance(field,QComboBox) else field.text().strip()
            if not value:
                error.setText("Vui lòng điền đầy đủ các trường.")
                field.setFocus()
                return
            values.append(value)
        try:
            submit(*values)
        except ValueError as exc:
            error.setText(str(exc))
            return
        dialog.accept()

    dialog.submitButton.clicked.connect(accept)
    if extra:
        dialog.registerButton.clicked.connect(extra)
    result = dialog.exec()
    dialog.deleteLater()
    return result
