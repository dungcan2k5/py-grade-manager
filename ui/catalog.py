from PySide6.QtWidgets import QMessageBox

from .auth import register
from .table import TablePage
from .widgets import TITLE, confirm, form


class CatalogPage(TablePage):
    def __init__(self, db, index):
        catalog = {
            1: ("sessions", db.sessions, "session"),
            2: ("students", db.students, "student"),
            3: ("subjects", db.subjects, "subject"),
            5: ("accounts", db.users, "register"),
        }
        name, records, dialog = catalog[index]
        super().__init__(db, name)
        self.records = records
        self.dialog = dialog
        self.accounts = records is db.users
        action = self.create_account if self.accounts else self.edit_item
        self.ui.addButton.clicked.connect(lambda: action())
        self.refresh()

    def create_account(self):
        if register(self.ui, self.db):
            self.refresh()

    def refresh(self):
        rows = []
        query = self.search.text().strip().casefold()
        for key, values in self.records.items():
            row = [key, values[0]] if self.accounts else [key, *values]
            if self.records is self.db.sessions:
                row[1] = self.db.subject(row[1])
            if query in " ".join(row).casefold():
                rows.append(row)
        self.show_rows(rows, None if self.accounts else self.edit_item)

    def edit_item(self,key=None):
        table = self.records
        values = [None, *table[key]] if key else [""] * (self.table.columnCount() - 2)
        if table is self.db.sessions:
            codes = list(self.db.subjects)
            if not codes:
                QMessageBox.information(self.ui,TITLE,"Hãy thêm môn thi trước.")
                return
            codes.sort(key=lambda code:code!=values[1])
            values[1] = {code:self.db.subject(code) for code in codes}
        def submit(*args):
            code = key or args[0].upper()
            if table is self.db.sessions and self.db.has_changes() and key:
                raise ValueError("Hãy lưu các thay đổi điểm trước khi sửa ca thi.")
            self.db.save_item(table,key,code,list(args if key else args[1:]))
        title = "Cập nhật " + key if key else None
        if form(self.ui, self.dialog, values, submit, title=title):
            self.search.clear()
            self.refresh()

    def remove(self, key):
        if not confirm(self.ui, f"Xóa bản ghi của {key}?"):
            return
        try:
            if self.db.has_changes():
                raise ValueError("Hãy lưu các thay đổi điểm trước khi xóa dữ liệu danh mục.")
            self.db.check_reference(self.records, key, True)
        except ValueError as exc:
            QMessageBox.warning(self.ui, TITLE, str(exc))
            return
        del self.records[key]
        self.refresh()
