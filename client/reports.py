from html import escape

from PySide6.QtGui import QPageLayout, QTextDocument
from PySide6.QtPrintSupport import QPrinter
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter


def export(path, headers, rows):
    if path.lower().endswith(".xlsx"):
        book = Workbook()
        sheet = book.active
        sheet.title = "Bảng điểm"
        for i, row in enumerate([headers, *rows], 1):
            for j, value in enumerate(row, 1):
                cell = sheet.cell(i, j, value)
                if isinstance(value, str):
                    cell.data_type = "s"
                if i == 1:
                    cell.font = Font(bold=True, color="FFFFFF")
                    cell.fill = PatternFill("solid", fgColor="225ACC")
        for j, col in enumerate(zip(headers,*rows), 1):
            sheet.column_dimensions[get_column_letter(j)].width = max(map(len,map(str,col))) + 6
        sheet.freeze_panes = "A2"
        sheet.auto_filter.ref = sheet.dimensions
        book.save(path)
        return

    printer = QPrinter(QPrinter.HighResolution)
    printer.setOutputFormat(QPrinter.PdfFormat)
    printer.setPageOrientation(QPageLayout.Landscape)
    printer.setOutputFileName(path)
    doc = QTextDocument()
    def line(row):
        return "<tr>" + "".join(f"<td>{escape(str(v))}</td>" for v in row) + "</tr>"
    doc.setHtml("<style>td {font: 9pt 'Segoe UI';border:1px solid #ced8e5;}"
                "thead {background:#e6efff}</style><h2>BẢNG ĐIỂM THI</h2>"
                "<table width='100%' cellspacing='0' cellpadding='5'><thead>"
                + line(headers) + "</thead>" + "".join(map(line, rows)) + "</table>")
    doc.print_(printer)
