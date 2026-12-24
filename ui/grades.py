from functools import partial
from pathlib import Path

from PySide6.QtWidgets import QFileDialog, QMessageBox

from reports import export
from .table import TablePage
from .widgets import TITLE, confirm, form, load_ui

HEAD = ["Mã SV","Họ và tên","Môn thi","Ca thi (Phòng - Ngày - Giờ)","Điểm thi","Người nhập","Trạng thái"]


class GradesPage(TablePage):
    def __init__(self, db, user, session, statistics=False):
        super().__init__(db, "statistics" if statistics else "grades")
        self.user = user
        self.session = session
        self.statistics = statistics
        self.selected = set()
        self.combo = self.ui.sessionCombo
        for key, values in db.sessions.items():
            subject = db.subjects[values[0]][0]
            self.combo.addItem(subject + " - " + db.session(key), key)
        self.combo.setCurrentIndex(max(0, self.combo.findData(self.session)))
        self.session = self.combo.currentData()
        self.combo.currentIndexChanged.connect(self.change_session)
        if not statistics:
            self.sort = self.ui.sortCombo
            self.add = self.ui.addButton
            self.save = self.ui.saveButton
            self.lock = self.ui.lockButton
            self.all_box = self.ui.selectAll
            self.sort.currentIndexChanged.connect(self.reset)
            self.add.clicked.connect(lambda: self.edit_grade())
            self.save.clicked.connect(self.commit)
            self.lock.clicked.connect(self.toggle_lock)
            self.all_box.clicked.connect(self.select_page)
        self.ui.pdfButton.clicked.connect(lambda: self.download("pdf"))
        self.ui.excelButton.clicked.connect(lambda: self.download("xlsx"))
        self.refresh()

    def change_session(self):
        self.session = self.combo.currentData()
        self.reset()

    def reset(self):
        self.selected.clear()
        self.go(0)

    def grade_rows(self):
        db, c = self.db,self.session
        result = []
        for (session,s),(score,user) in db.grades.items():
            if session != c:
                continue
            name = db.students[s][0]
            if not self.statistics and self.search.text().strip().casefold() not in (s+" "+name).casefold():
                continue
            result.append([s,name,db.subject(db.sessions[c][0]),db.session(c),score,user,
                           "Đã khóa" if c in db.locked else "Đang mở"])
        index = self.sort.currentIndex() if not self.statistics else 0
        return sorted(result,key=lambda r:r[[0,4,4,1][index]],reverse=index==1)

    def refresh(self):
        if self.statistics:
            self.chart()
            return
        locked = self.session in self.db.locked
        rows = self.grade_rows()
        self.add.setEnabled(bool(self.session) and not locked)
        self.save.setText("Lưu thay đổi *" if self.db.has_changes() else "Lưu thay đổi")
        self.lock.setText("Mở khóa" if locked else "Khóa bảng điểm")
        self.lock.setEnabled(locked or any(c == self.session for c, s in self.db.grades))
        self.show_rows(rows, None if locked else self.edit_grade, self.checkbox)
        self.all_box.setChecked(bool(self.visible_keys) and self.visible_keys <= self.selected)

    def checkbox(self, key):
        check = load_ui("row_check")
        check.setChecked(key in self.selected)
        check.toggled.connect(partial(self.select_one, key))
        return check

    def select_page(self,on):
        if on:
            self.selected.update(self.visible_keys)
        else:
            self.selected.difference_update(self.visible_keys)
        self.refresh()

    def select_one(self,key,on):
        (self.selected.add if on else self.selected.discard)(key)
        self.all_box.setChecked(self.visible_keys <= self.selected)

    def edit_grade(self,key=None):
        db,c = self.db,self.session
        options = {s:f"{s} - {v[0]}" for s,v in db.students.items()
                   if (s==key if key else (c,s) not in db.grades)}
        if not options:
            QMessageBox.information(self.ui,TITLE,"Không còn sinh viên chưa nhập điểm. Hãy thêm sinh viên hoặc chọn ca khác.")
            return
        score = str(db.grades[c,key][0]) if key else ""
        def submit(s,value):
            nonlocal key
            db.grade(c,s,value,self.user,bool(key))
            key = s
        title = "Sửa điểm" if key else None
        if form(self.ui, "grade", [options, score], submit, title, self.combo.currentText()):
            self.search.clear()
            self.number = next(i for i,r in enumerate(self.grade_rows()) if r[0]==key)//10
            self.refresh()

    def remove(self, key):
        if confirm(self.ui, f"Xóa bản ghi của {key}?"):
            del self.db.grades[self.session, key]
            self.selected.discard(key)
            self.refresh()

    def commit(self):
        self.db.save_grades()
        self.refresh()
        self.ui.window().statusBar().showMessage("Đã lưu bảng điểm trong phiên này.",4000)

    def toggle_lock(self):
        if not confirm(self.ui, self.lock.text().strip()+" cho "+self.combo.currentText()+"?"):
            return
        self.db.locked.symmetric_difference_update({self.session})
        self.commit()

    def chart(self):
        scores = [row[4] for row in self.grade_rows()]
        n = len(scores)
        passed = sum(x >= 5 for x in scores)
        self.ui.summary.setText(
            f"{n} sinh viên     •     Trung bình {sum(scores)/n:.2f}     •     Đạt từ 5 điểm {passed/n:.1%}"
            if n else "Chưa có điểm cho ca thi này."
        )
        ranges = [(0, 5, "Dưới 5"), (5, 6.5, "5 đến dưới 6,5"),
                  (6.5, 8, "6,5 đến dưới 8"), (8, 11, "8 đến 10")]
        for i, (low, high, text) in enumerate(ranges):
            label = getattr(self.ui, f"rangeLabel{i}")
            bar = getattr(self.ui, f"bar{i}")
            label.setVisible(bool(n))
            bar.setVisible(bool(n))
            if n:
                count = sum(low <= x < high for x in scores)
                label.setText(f"{text}     •     {count} sinh viên ({count/n:.1%})")
                bar.setRange(0, n)
                bar.setValue(count)

    def download(self,ext):
        rows = [row for row in self.grade_rows() if not self.selected or row[0] in self.selected]
        if not rows:
            QMessageBox.information(self.ui,TITLE,"Chưa có điểm để xuất.")
            return
        path,_ = QFileDialog.getSaveFileName(self.ui,"Xuất bảng điểm","BangDiem."+ext,f"{ext.upper()} (*.{ext})")
        if path:
            if not path.lower().endswith("."+ext):
                path += "."+ext
            try:
                export(path,HEAD,rows)
                if not Path(path).stat().st_size:
                    raise OSError("Tệp trống.")
            except (OSError,ValueError) as exc:
                QMessageBox.warning(self.ui,TITLE,str(exc))
            else:
                QMessageBox.information(self.ui,TITLE,f"Đã xuất {len(rows)} dòng.")
