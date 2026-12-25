from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHeaderView, QTableWidgetItem

from .widgets import load_ui


class TablePage:
    def __init__(self, db, name):
        self.db = db
        self.number = 0
        self.ui = load_ui(name)
        if name != "statistics":
            self.table = self.ui.recordsTable
            self.search = self.ui.search
            self.search.textChanged.connect(self.reset)
            self.ui.previousButton.clicked.connect(lambda: self.go(self.number - 1))
            self.ui.nextButton.clicked.connect(lambda: self.go(self.number + 1))

    def reset(self):
        self.go(0)

    def go(self,n):
        self.number = n
        self.refresh()

    def show_rows(self, rows, edit=None, checkbox=None):
        # Cột chọn chỉ có trên bảng điểm.
        offset = int(checkbox is not None)
        count = len(rows)
        last = max(0,(count-1)//10)
        self.number = min(last,self.number)
        start = 10*self.number
        visible = rows[start:start+10]
        t = self.table
        t.setRowCount(0)
        t.setRowCount(len(visible))
        h = t.horizontalHeader()
        h.setSectionResizeMode(QHeaderView.ResizeToContents)
        h.setSectionResizeMode(2 + offset, QHeaderView.Stretch)
        self.visible_keys = {row[0] for row in visible}
        for i, row in enumerate(visible):
            key = row[0]
            if checkbox:
                t.setCellWidget(i, 0, checkbox(key))
            for j,value in enumerate([start+i+1,*row],offset):
                cell = QTableWidgetItem(str(value))
                cell.setToolTip(str(value))
                if j==offset or (checkbox and j == 6):
                    cell.setTextAlignment(Qt.AlignCenter)
                t.setItem(i,j,cell)
            if edit:
                controls = load_ui("row_actions")
                controls.editButton.clicked.connect(lambda checked=False, code=key: edit(code))
                controls.deleteButton.clicked.connect(lambda checked=False, code=key: self.remove(code))
                t.setCellWidget(i, t.columnCount()-1, controls)
        self.ui.previousButton.setEnabled(self.number > 0)
        self.ui.nextButton.setEnabled(self.number < last)
        self.ui.pageLabel.setText(f"Trang {self.number + 1}/{last + 1}")
        info = f"Hiển thị {start+1} – {start+len(visible)} trên {count} bản ghi" if count else "Không có dữ liệu"
        self.ui.countLabel.setText(info)
