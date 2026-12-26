import io
from pathlib import Path

import matplotlib
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from matplotlib.ticker import MaxNLocator
from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QBrush, QColor
from PySide6.QtWidgets import QFileDialog, QHeaderView, QMessageBox, QTableWidgetItem

from api import ApiClient, ApiError
from reports import export_report_excel, export_report_pdf
from .grades import EXPORT_HEADERS
from .icons import svg_icon
from .widgets import TITLE, load_ui

matplotlib.rcParams["font.family"] = "Segoe UI"
matplotlib.rcParams["axes.unicode_minus"] = False


class StatisticsPage:
    """Trang Thống kê & Báo cáo: Tổng số sinh viên, biểu đồ cột phân phối điểm theo từng môn, xuất PDF/Excel."""

    def __init__(self, api, subject_id: int | str = "ALL"):
        self.api = api
        self.ui = load_ui("statistics")
        self.subject_id: int | str = subject_id
        self._subjects: list[dict] = []
        self._last_stats: dict | None = None

        self.subject_combo = self.ui.subjectCombo
        self.subject_combo.currentIndexChanged.connect(self.change_subject)

        self.ui.pdfButton.setIcon(svg_icon("pdf", 15, "#DC2626"))
        self.ui.pdfButton.setIconSize(QSize(15, 15))
        self.ui.excelButton.setIcon(svg_icon("excel", 15, "#15803D"))
        self.ui.excelButton.setIconSize(QSize(15, 15))

        self.ui.pdfButton.clicked.connect(lambda: self.download_report("pdf"))
        self.ui.excelButton.clicked.connect(lambda: self.download_report("xlsx"))

        self.figure = Figure(figsize=(6.4, 3.8), dpi=100, facecolor="#FFFFFF")
        self.canvas = FigureCanvasQTAgg(self.figure)
        self.ui.chartLayout.addWidget(self.canvas)

        self.reload_data()

    def reload_data(self):
        try:
            self._subjects = self.api.list_subjects(only_assigned=not self.api.is_admin())
        except ApiError as exc:
            QMessageBox.warning(self.ui, TITLE, str(exc))
            return

        self.subject_combo.blockSignals(True)
        try:
            target = self.subject_id
            self.subject_combo.clear()
            self.subject_combo.addItem("Tất cả môn học", "ALL")
            for sub in self._subjects:
                self.subject_combo.addItem(
                    f"[{sub['subject_id']}] {sub['subject_name']}",
                    sub["subject_id"],
                )
            idx = self.subject_combo.findData(target)
            self.subject_combo.setCurrentIndex(max(0, idx))
            self.subject_id = self.subject_combo.currentData()
        finally:
            self.subject_combo.blockSignals(False)

        self.refresh()

    def change_subject(self):
        self.subject_id = self.subject_combo.currentData()
        self.refresh()

    def refresh(self):
        try:
            marks_rows = self.api.list_marks(
                subject_id=self.subject_id,
                only_assigned=not self.api.is_admin(),
            )
            students = self.api.list_students()
        except ApiError as exc:
            QMessageBox.warning(self.ui, TITLE, str(exc))
            return

        stats = ApiClient.compute_statistics(
            marks_rows=marks_rows,
            total_system_students=len(students),
            subject_id=self.subject_id,
            subject_label=self.subject_combo.currentText() or "Tất cả môn học",
        )
        self._last_stats = stats

        self.ui.kpiTotalValue.setText(str(stats["total_students"]))
        if self.subject_id == "ALL":
            self.ui.kpiTotalSub.setText(
                f"Tổng SV hệ thống: {stats['total_system_students']}  •  {stats['total_records']} lượt điểm"
            )
        else:
            self.ui.kpiTotalSub.setText(
                f"Tổng SV trong hệ thống: {stats['total_system_students']}"
            )

        if stats["avg_mark"] is not None:
            self.ui.kpiAvgValue.setText(f"{stats['avg_mark']:.2f}")
            self.ui.kpiAvgSub.setText(
                f"Cao nhất: {stats['max_mark']:.1f}  •  Thấp nhất: {stats['min_mark']:.1f}"
            )
        else:
            self.ui.kpiAvgValue.setText("--")
            self.ui.kpiAvgSub.setText("Chưa có dữ liệu điểm")

        self.ui.kpiPassValue.setText(f"{stats['passed_percent']:.1f}%")
        self.ui.kpiPassSub.setText(
            f"{stats['passed_count']} / {stats['total_records']} bản ghi đạt"
        )

        self.ui.kpiBannedValue.setText(str(stats["banned_count"]))
        self.ui.kpiBannedSub.setText(f"Chiếm {stats['banned_percent']:.1f}% tổng số bản ghi")

        self.ui.chartTitle.setText(f"Biểu đồ cột phân phối điểm — {stats['subject_label']}")
        self._draw_bar_chart(stats)
        self._fill_summary_table(stats)

    def _draw_bar_chart(self, stats: dict):
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        ax.set_facecolor("#FFFFFF")

        bins = stats["bins"]
        total = stats["total_records"]
        labels = [f"{b['range']}\n({b['label']})" for b in bins]
        counts = [b["count"] for b in bins]
        colors = [b["color"] for b in bins]

        x = range(len(labels))
        bars = ax.bar(x, counts, width=0.58, color=colors, edgecolor="#FFFFFF", linewidth=1.2, zorder=3)

        ax.set_xticks(list(x))
        ax.set_xticklabels(labels, fontsize=8.5, color="#334155")
        ax.set_ylabel("Số lượng sinh viên", fontsize=9.5, fontweight="bold", color="#334155")
        ax.yaxis.set_major_locator(MaxNLocator(integer=True))
        ax.grid(axis="y", linestyle="--", linewidth=0.7, color="#E2E8F0", zorder=0)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color("#CBD5E1")
        ax.spines["bottom"].set_color("#CBD5E1")
        ax.tick_params(axis="y", colors="#475569", labelsize=8.5)

        max_count = max(counts) if counts else 0
        ax.set_ylim(0, max(4, max_count * 1.24))

        for bar, b in zip(bars, bins):
            h = bar.get_height()
            pct = b["percent"]
            text = f"{int(h)}\n({pct:.1f}%)" if total else "0"
            ax.annotate(
                text,
                xy=(bar.get_x() + bar.get_width() / 2, h),
                xytext=(0, 4),
                textcoords="offset points",
                ha="center",
                va="bottom",
                fontsize=8,
                fontweight="bold",
                color="#1E293B",
            )

        if not total:
            ax.text(
                0.5,
                0.5,
                "Chưa có dữ liệu điểm cho môn học này",
                transform=ax.transAxes,
                ha="center",
                va="center",
                fontsize=10,
                color="#64748B",
            )

        self.figure.tight_layout(pad=1.2)
        self.canvas.draw()

    def _fill_summary_table(self, stats: dict):
        table = self.ui.summaryTable
        bins = stats["bins"]
        table.setRowCount(len(bins) + 1)
        header = table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents)

        for i, b in enumerate(bins):
            vals = [b["range"], b["label"], str(b["count"]), f"{b['percent']:.1f}%"]
            for j, v in enumerate(vals):
                item = QTableWidgetItem(v)
                item.setTextAlignment(Qt.AlignCenter if j != 1 else (Qt.AlignVCenter | Qt.AlignLeft))
                if j == 1:
                    item.setForeground(QBrush(QColor(b["color"])))
                    f = item.font()
                    f.setBold(True)
                    item.setFont(f)
                table.setItem(i, j, item)

        total_row = len(bins)
        totals = [
            "Tổng cộng",
            f"{stats['total_students']} SV ({stats['banned_count']} cấm thi)",
            str(stats["total_records"]),
            "100.0%" if stats["total_records"] else "0.0%",
        ]
        for j, v in enumerate(totals):
            item = QTableWidgetItem(v)
            item.setBackground(QBrush(QColor("#F8FAFC")))
            item.setForeground(QBrush(QColor("#0F172A")))
            f = item.font()
            f.setBold(True)
            item.setFont(f)
            item.setTextAlignment(Qt.AlignCenter if j != 1 else (Qt.AlignVCenter | Qt.AlignLeft))
            table.setItem(total_row, j, item)

    def _chart_png_bytes(self) -> bytes:
        buf = io.BytesIO()
        self.figure.savefig(buf, format="png", dpi=160, bbox_inches="tight", facecolor="#FFFFFF")
        return buf.getvalue()

    def download_report(self, ext: str):
        stats = self._last_stats
        if not stats or not stats["total_records"]:
            QMessageBox.information(self.ui, TITLE, "Chưa có dữ liệu điểm để xuất báo cáo.")
            return

        default_name = f"BaoCaoThongKe_{self.subject_id}.{ext}"
        file_filter = "Excel (*.xlsx)" if ext == "xlsx" else "PDF (*.pdf)"
        path, _ = QFileDialog.getSaveFileName(self.ui, "Xuất báo cáo thống kê", default_name, file_filter)
        if not path:
            return
        if not path.lower().endswith("." + ext):
            path += "." + ext

        chart_png = self._chart_png_bytes()
        grade_rows = [
            [
                r["student_id"],
                r["full_name"],
                r["subject_id"],
                r["subject_name"],
                round(r["mark"], 1),
                r["last_updated_by"],
                r["status"],
            ]
            for r in stats["rows"]
        ]
        try:
            if ext == "xlsx":
                export_report_excel(path, stats, chart_png, EXPORT_HEADERS, grade_rows)
            else:
                export_report_pdf(path, stats, chart_png, EXPORT_HEADERS, grade_rows)
            if not Path(path).stat().st_size:
                raise OSError("Tệp báo cáo trống.")
        except (OSError, ValueError) as exc:
            QMessageBox.warning(self.ui, TITLE, f"Lỗi khi xuất báo cáo: {exc}")
        else:
            QMessageBox.information(self.ui, TITLE, f"Đã xuất báo cáo thống kê thành công:\n{path}")
