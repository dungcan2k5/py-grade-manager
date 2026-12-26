from PySide6.QtCore import Qt
from PySide6.QtGui import QBrush, QColor, QPen
from PySide6.QtWidgets import (
    QHeaderView,
    QLabel,
    QLineEdit,
    QVBoxLayout,
    QPushButton,
    QStyledItemDelegate,
    QTableWidgetItem,
)

from .icons import svg_icon
from .widgets import load_ui, make_actions_cell

PAGE_SIZE = 10


class RowHighlightDelegate(QStyledItemDelegate):
    """Vẽ nền ô (kể cả dòng đỏ Cấm thi) và đường kẻ ngang mảnh sắc nét không bị QSS ghi đè."""

    def paint(self, painter, option, index):
        bg = index.data(Qt.BackgroundRole)
        bg_color = bg.color() if isinstance(bg, QBrush) else QColor("#FFFFFF")
        painter.save()
        painter.fillRect(option.rect, bg_color)
        border_hex = "#FCA5A5" if bg_color.name().upper() == "#FEE2E2" else "#F1F5F9"
        painter.setPen(QPen(QColor(border_hex), 1))
        painter.drawLine(option.rect.bottomLeft(), option.rect.bottomRight())
        painter.restore()

        opt = type(option)(option)
        opt.rect = option.rect.adjusted(8, 0, -8, -1)
        super().paint(painter, opt, index)


class TablePage:
    def __init__(self, api, name: str):
        self.api = api
        self.number = 0
        self.ui = load_ui(name)
        self.sort_col: int | None = None
        self.sort_order: Qt.SortOrder = Qt.AscendingOrder
        self.sortable_columns: dict[int, callable] = {}
        self.visible_keys: set = set()

        if hasattr(self.ui, "recordsTable"):
            self.table = self.ui.recordsTable
            self.ui.cardLayout.setContentsMargins(0, 0, 0, 0)
            self.empty_text = {
                "grades": "Chưa có điểm thi",
                "students": "Chưa có sinh viên",
                "subjects": "Chưa có môn học",
                "accounts": "Chưa có tài khoản",
            }[name]
            self.empty = QLabel(self.table.viewport())
            self.empty.setObjectName("emptyState")
            self.empty.setAlignment(Qt.AlignCenter)
            self.empty.setAttribute(Qt.WA_TransparentForMouseEvents)
            self.empty.hide()
            QVBoxLayout(self.table.viewport()).addWidget(self.empty)
            self.table.setItemDelegate(RowHighlightDelegate(self.table))
            header = self.table.horizontalHeader()
            header.setSectionsClickable(True)
            header.setSortIndicatorShown(True)
            header.setHighlightSections(False)
            header.sectionClicked.connect(self.on_header_clicked)

        if hasattr(self.ui, "search"):
            self.search = self.ui.search
            self.search.setAccessibleName(self.ui.searchLabel.text())
            self.ui.searchLabel.hide()
            if hasattr(self.ui, "addSpacerLabel"):
                self.ui.addSpacerLabel.hide()
            self.search.setClearButtonEnabled(True)
            self.search.addAction(
                svg_icon("search", 15, "#64748B"), QLineEdit.ActionPosition.LeadingPosition
            )
            self.search.textChanged.connect(self.reset)

    def reset(self):
        self.go(0)

    def go(self, page_index: int):
        self.number = max(0, page_index)
        self.refresh()

    def set_sort(self, col: int, order: Qt.SortOrder, refresh: bool = True):
        if col not in self.sortable_columns:
            return
        self.sort_col = col
        self.sort_order = order
        header = self.table.horizontalHeader()
        header.setSortIndicator(col, order)
        self.on_sort_changed(col, order)
        if refresh:
            self.number = 0
            self.refresh()

    def on_header_clicked(self, col: int):
        if col not in self.sortable_columns:
            # Giữ nguyên mũi tên sắp xếp ở cột cũ nếu click vào cột không sắp xếp (STT/Checkbox/Thao tác)
            if self.sort_col is not None:
                self.table.horizontalHeader().setSortIndicator(self.sort_col, self.sort_order)
            return
        if self.sort_col == col:
            new_order = (
                Qt.DescendingOrder
                if self.sort_order == Qt.AscendingOrder
                else Qt.AscendingOrder
            )
        else:
            new_order = Qt.AscendingOrder
        self.set_sort(col, new_order, refresh=True)

    def on_sort_changed(self, col: int, order: Qt.SortOrder):
        pass

    def apply_sort(self, items: list) -> list:
        if self.sort_col is not None and self.sort_col in self.sortable_columns:
            key_fn = self.sortable_columns[self.sort_col]
            reverse = self.sort_order == Qt.DescendingOrder
            return sorted(items, key=key_fn, reverse=reverse)
        return items

    def show_rows(
        self,
        records: list,
        cells_fn,
        key_fn,
        *,
        edit_fn=None,
        delete_fn=None,
        can_edit_fn=None,
        can_delete_fn=None,
        edit_tooltip: str = "Sửa",
        checkbox_fn=None,
        custom_cell_fn=None,
        row_style_fn=None,
        center_cols: set[int] | None = None,
        stretch_cols: set[int] | None = None,
        show_actions_col: bool = True,
    ):
        center_cols = center_cols or set()
        stretch_cols = stretch_cols or set()
        offset = int(checkbox_fn is not None)

        count = len(records)
        total_pages = max(1, (count + PAGE_SIZE - 1) // PAGE_SIZE)
        self.number = min(total_pages - 1, max(0, self.number))
        start = PAGE_SIZE * self.number
        visible = records[start : start + PAGE_SIZE]

        t = self.table
        t.setRowCount(0)
        t.setRowCount(len(visible))

        actions_col = t.columnCount() - 1
        t.setColumnHidden(actions_col, not show_actions_col)

        header = t.horizontalHeader()
        for col in range(t.columnCount()):
            if col in stretch_cols:
                header.setSectionResizeMode(col, QHeaderView.Stretch)
            else:
                header.setSectionResizeMode(col, QHeaderView.ResizeToContents)
        if checkbox_fn is not None:
            header.setSectionResizeMode(0, QHeaderView.Fixed)
            t.setColumnWidth(0, 42)
        if show_actions_col:
            header.setSectionResizeMode(actions_col, QHeaderView.Fixed)
            t.setColumnWidth(actions_col, 92 if (edit_fn and delete_fn) else 64)

        self.visible_keys = {key_fn(rec) for rec in visible}

        for row_idx, rec in enumerate(visible):
            key = key_fn(rec)
            bg_hex, fg_hex, is_bold = (
                row_style_fn(rec) if row_style_fn else ("#FFFFFF", "#0F172A", False)
            )
            bg_brush = QBrush(QColor(bg_hex))
            fg_brush = QBrush(QColor(fg_hex))

            if checkbox_fn is not None:
                chk_widget = checkbox_fn(key, bg_hex)
                t.setCellWidget(row_idx, 0, chk_widget)

            values = [start + row_idx + 1, *cells_fn(rec)]
            for idx, val in enumerate(values):
                col = offset + idx
                if custom_cell_fn:
                    widget = custom_cell_fn(rec, col, val, bg_hex)
                    if widget is not None:
                        t.setCellWidget(row_idx, col, widget)
                        continue
                item = QTableWidgetItem(str(val))
                item.setToolTip(str(val))
                item.setBackground(bg_brush)
                item.setForeground(fg_brush)
                if is_bold:
                    font = item.font()
                    font.setBold(True)
                    item.setFont(font)
                if col in center_cols or col == offset:
                    item.setTextAlignment(Qt.AlignCenter)
                else:
                    item.setTextAlignment(Qt.AlignVCenter | Qt.AlignLeft)
                t.setItem(row_idx, col, item)

            if show_actions_col:
                border_hex = "#FCA5A5" if bg_hex.upper() == "#FEE2E2" else "#F1F5F9"
                allow_edit = edit_fn is not None and (can_edit_fn(rec) if can_edit_fn else True)
                allow_del = delete_fn is not None and (can_delete_fn(rec) if can_delete_fn else True)
                controls = make_actions_cell(
                    on_edit=(lambda checked=False, k=key: edit_fn(k)) if allow_edit else None,
                    on_delete=(lambda checked=False, k=key: delete_fn(k)) if allow_del else None,
                    edit_tooltip=edit_tooltip,
                    row_bg=bg_hex,
                    border_color=border_hex,
                )
                t.setCellWidget(row_idx, actions_col, controls)

        filtered = self.search.text().strip() or getattr(self, "subject_id", "ALL") != "ALL"
        self.empty.setText("Không tìm thấy kết quả phù hợp" if filtered else self.empty_text)
        self.empty.setVisible(not count)
        self.ui.countLabel.setVisible(bool(count))
        self.ui.paginationContainer.setVisible(total_pages > 1)
        self._render_pagination(total_pages)
        info = (
            f"Hiển thị {start + 1} - {start + len(visible)} trên {count} bản ghi"
            if count
            else "Không có dữ liệu"
        )
        self.ui.countLabel.setText(info)

    def _render_pagination(self, total_pages: int):
        layout = self.ui.paginationLayout
        while layout.count():
            child = layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()

        if total_pages <= 1:
            return

        def make_btn(label: str, target_page: int, enabled: bool = True, active: bool = False):
            btn = QPushButton(label)
            btn.setCursor(Qt.PointingHandCursor if enabled else Qt.ArrowCursor)
            btn.setProperty("variant", "page-active" if active else "page")
            btn.setEnabled(enabled)
            if enabled and not active:
                btn.clicked.connect(lambda checked=False, p=target_page: self.go(p))
            layout.addWidget(btn)

        cur = self.number
        make_btn("«", 0, enabled=cur > 0)
        make_btn("‹", cur - 1, enabled=cur > 0)

        window_start = max(0, cur - 2)
        window_end = min(total_pages, window_start + 5)
        window_start = max(0, window_end - 5)

        for p in range(window_start, window_end):
            make_btn(str(p + 1), p, enabled=True, active=(p == cur))

        make_btn("›", cur + 1, enabled=cur < total_pages - 1)
        make_btn("»", total_pages - 1, enabled=cur < total_pages - 1)
