import base64
import io
from datetime import datetime
from html import escape

from openpyxl import Workbook
from openpyxl.drawing.image import Image as XLImage
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from PySide6.QtGui import QPageLayout, QTextDocument
from PySide6.QtPrintSupport import QPrinter

from api import STATUS_BANNED

_THIN_SIDE = Side(border_style="thin", color="CBD5E1")
_CELL_BORDER = Border(left=_THIN_SIDE, right=_THIN_SIDE, top=_THIN_SIDE, bottom=_THIN_SIDE)


def _now_str() -> str:
    return datetime.now().strftime("%d/%m/%Y %H:%M")


def _write_grade_sheet(ws, headers: list[str], rows: list[list], title: str, subtitle: str):
    num_cols = len(headers) + 1  # Thêm cột STT

    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=num_cols)
    t_cell = ws.cell(1, 1, title)
    t_cell.font = Font(name="Segoe UI", size=14, bold=True, color="0F172A")
    t_cell.alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[1].height = 28

    meta = f"{subtitle}  •  Xuất lúc: {_now_str()}" if subtitle else f"Xuất lúc: {_now_str()}"
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=num_cols)
    m_cell = ws.cell(2, 1, meta)
    m_cell.font = Font(name="Segoe UI", size=10, italic=True, color="475569")
    m_cell.alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[2].height = 20

    header_row_idx = 4
    full_headers = ["STT", *headers]
    header_fill = PatternFill("solid", fgColor="1E3A8A")
    header_font = Font(name="Segoe UI", size=10, bold=True, color="FFFFFF")

    for col_idx, text in enumerate(full_headers, 1):
        cell = ws.cell(header_row_idx, col_idx, text)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = _CELL_BORDER
    ws.row_dimensions[header_row_idx].height = 24

    banned_fill = PatternFill("solid", fgColor="FEE2E2")
    banned_font = Font(name="Segoe UI", size=10, bold=True, color="991B1B")
    normal_font = Font(name="Segoe UI", size=10, color="0F172A")

    for r_offset, row in enumerate(rows, 1):
        excel_row = header_row_idx + r_offset
        is_banned = any(str(v).strip() == STATUS_BANNED for v in row)
        full_row = [r_offset, *row]
        for col_idx, val in enumerate(full_row, 1):
            cell = ws.cell(excel_row, col_idx, val)
            if isinstance(val, str):
                cell.data_type = "s"
            cell.border = _CELL_BORDER
            cell.font = banned_font if is_banned else normal_font
            if is_banned:
                cell.fill = banned_fill
            if col_idx in (1, 2, 4, 6, 7, 8):
                cell.alignment = Alignment(horizontal="center", vertical="center")
            else:
                cell.alignment = Alignment(horizontal="left", vertical="center")
        ws.row_dimensions[excel_row].height = 21

    # Tự động cân chỉnh độ rộng cột
    for col_idx in range(1, num_cols + 1):
        col_values = [full_headers[col_idx - 1]] + [
            ([idx, *r])[col_idx - 1] for idx, r in enumerate(rows, 1)
        ]
        max_len = max((len(str(v)) for v in col_values), default=8)
        ws.column_dimensions[get_column_letter(col_idx)].width = min(max_len + 6, 42)

    ws.freeze_panes = f"A{header_row_idx + 1}"
    ws.auto_filter.ref = f"A{header_row_idx}:{get_column_letter(num_cols)}{header_row_idx + len(rows)}"


def export_grades_excel(
    path: str,
    headers: list[str],
    rows: list[list],
    title: str = "BẢNG ĐIỂM THI SINH VIÊN",
    subtitle: str = "",
):
    wb = Workbook()
    ws = wb.active
    ws.title = "Bảng điểm"
    _write_grade_sheet(ws, headers, rows, title, subtitle)
    wb.save(path)


def _grades_html_table(headers: list[str], rows: list[list]) -> str:
    head_html = "<tr><th>STT</th>" + "".join(f"<th>{escape(str(h))}</th>" for h in headers) + "</tr>"
    body_parts = []
    for idx, row in enumerate(rows, 1):
        is_banned = any(str(v).strip() == STATUS_BANNED for v in row)
        tr_class = ' class="banned"' if is_banned else ""
        cells = f'<td class="center">{idx}</td>' + "".join(
            f'<td class="{"center" if j in (0, 2, 4, 5, 6) else ""}">{escape(str(v))}</td>'
            for j, v in enumerate(row)
        )
        body_parts.append(f"<tr{tr_class}>{cells}</tr>")
    return f"<table><thead>{head_html}</thead><tbody>{''.join(body_parts)}</tbody></table>"


def _print_html_pdf(path: str, html: str):
    printer = QPrinter(QPrinter.HighResolution)
    printer.setOutputFormat(QPrinter.PdfFormat)
    printer.setPageOrientation(QPageLayout.Landscape)
    printer.setOutputFileName(path)
    doc = QTextDocument()
    doc.setHtml(html)
    doc.print_(printer)


_PDF_CSS = """
<style>
  body { font-family: 'Segoe UI', Arial, sans-serif; color: #0F172A; font-size: 9pt; }
  h1 { font-size: 15pt; color: #1E3A8A; margin: 0 0 4px 0; text-align: center; }
  h2 { font-size: 11pt; color: #1E3A8A; margin: 14px 0 6px 0; }
  .meta { text-align: center; color: #475569; font-size: 9pt; margin-bottom: 12px; }
  table { width: 100%; border-collapse: collapse; margin-top: 6px; }
  th { background-color: #1E3A8A; color: #FFFFFF; font-weight: bold; padding: 6px 7px; border: 1px solid #1E3A8A; text-align: center; }
  td { padding: 5px 7px; border: 1px solid #CBD5E1; }
  td.center { text-align: center; }
  tr.banned td { background-color: #FEE2E2; color: #991B1B; font-weight: bold; }
  table.kpi td { background-color: #F8FAFC; text-align: center; padding: 10px; border: 1px solid #CBD5E1; }
  .kpi-title { font-size: 8pt; color: #64748B; font-weight: bold; }
  .kpi-val { font-size: 14pt; font-weight: bold; color: #1E3A8A; margin-top: 4px; }
  .kpi-val-red { font-size: 14pt; font-weight: bold; color: #DC2626; margin-top: 4px; }
  .chart-wrap { text-align: center; margin: 12px 0; }
</style>
"""


def export_grades_pdf(
    path: str,
    headers: list[str],
    rows: list[list],
    title: str = "BẢNG ĐIỂM THI SINH VIÊN",
    subtitle: str = "",
):
    meta = f"{escape(subtitle)}  •  Xuất lúc: {_now_str()}" if subtitle else f"Xuất lúc: {_now_str()}"
    html = (
        f"{_PDF_CSS}"
        f"<h1>{escape(title)}</h1>"
        f'<div class="meta">{meta}</div>'
        f"{_grades_html_table(headers, rows)}"
    )
    _print_html_pdf(path, html)


def export_report_pdf(
    path: str,
    stats: dict,
    chart_png_bytes: bytes,
    grade_headers: list[str],
    grade_rows: list[list],
):
    chart_b64 = base64.b64encode(chart_png_bytes).decode("ascii")
    avg_text = f"{stats['avg_mark']:.2f}" if stats["avg_mark"] is not None else "--"
    max_text = f"{stats['max_mark']:.1f}" if stats["max_mark"] is not None else "--"
    min_text = f"{stats['min_mark']:.1f}" if stats["min_mark"] is not None else "--"

    bins_rows_html = "".join(
        f"<tr>"
        f'<td class="center">{escape(b["range"])}</td>'
        f"<td>{escape(b['label'])}</td>"
        f'<td class="center">{b["count"]}</td>'
        f'<td class="center">{b["percent"]:.1f}%</td>'
        f"</tr>"
        for b in stats["bins"]
    )

    html = f"""
    {_PDF_CSS}
    <h1>BÁO CÁO THỐNG KÊ ĐIỂM THI</h1>
    <div class="meta">Phạm vi: {escape(stats['subject_label'])} &nbsp;•&nbsp; Xuất lúc: {_now_str()}</div>

    <table class="kpi">
      <tr>
        <td>
          <div class="kpi-title">TỔNG SỐ SINH VIÊN</div>
          <div class="kpi-val">{stats['total_students']}</div>
          <div style="font-size:8pt;color:#64748B;">Hệ thống: {stats['total_system_students']} SV</div>
        </td>
        <td>
          <div class="kpi-title">ĐIỂM TRUNG BÌNH</div>
          <div class="kpi-val">{avg_text}</div>
          <div style="font-size:8pt;color:#64748B;">Cao nhất: {max_text} | Thấp nhất: {min_text}</div>
        </td>
        <td>
          <div class="kpi-title">TỶ LỆ ĐẠT (≥ 5.0)</div>
          <div class="kpi-val" style="color:#16A34A;">{stats['passed_percent']:.1f}%</div>
          <div style="font-size:8pt;color:#64748B;">{stats['passed_count']} / {stats['total_records']} bản ghi</div>
        </td>
        <td style="background-color:#FEF2F2;">
          <div class="kpi-title">SINH VIÊN CẤM THI</div>
          <div class="kpi-val-red">{stats['banned_count']}</div>
          <div style="font-size:8pt;color:#991B1B;">Chiếm {stats['banned_percent']:.1f}%</div>
        </td>
      </tr>
    </table>

    <h2>1. Biểu đồ cột phân phối điểm thi</h2>
    <div class="chart-wrap">
      <img src="data:image/png;base64,{chart_b64}" width="640" />
    </div>

    <h2>2. Bảng tổng hợp phân phối điểm</h2>
    <table>
      <thead>
        <tr><th>Mức điểm</th><th>Xếp loại</th><th>Số lượng</th><th>Tỷ lệ (%)</th></tr>
      </thead>
      <tbody>{bins_rows_html}</tbody>
    </table>

    <h2>3. Danh sách điểm thi chi tiết (Dòng đỏ: Cấm thi)</h2>
    {_grades_html_table(grade_headers, grade_rows)}
    """
    _print_html_pdf(path, html)


def export_report_excel(
    path: str,
    stats: dict,
    chart_png_bytes: bytes,
    grade_headers: list[str],
    grade_rows: list[list],
):
    wb = Workbook()

    # Sheet 1: Báo cáo thống kê + biểu đồ
    ws1 = wb.active
    ws1.title = "Báo cáo thống kê"

    ws1.merge_cells("A1:D1")
    ws1["A1"] = "BÁO CÁO THỐNG KÊ ĐIỂM THI"
    ws1["A1"].font = Font(name="Segoe UI", size=14, bold=True, color="1E3A8A")
    ws1["A1"].alignment = Alignment(horizontal="center", vertical="center")
    ws1.row_dimensions[1].height = 28

    ws1.merge_cells("A2:D2")
    ws1["A2"] = f"Phạm vi: {stats['subject_label']}  •  Xuất lúc: {_now_str()}"
    ws1["A2"].font = Font(name="Segoe UI", size=10, italic=True, color="475569")
    ws1["A2"].alignment = Alignment(horizontal="center", vertical="center")

    avg_val = round(stats["avg_mark"], 2) if stats["avg_mark"] is not None else "--"
    kpi_rows = [
        ("Chỉ số thống kê", "Giá trị"),
        ("Tổng số sinh viên (theo môn)", stats["total_students"]),
        ("Tổng số sinh viên toàn hệ thống", stats["total_system_students"]),
        ("Tổng số bản ghi điểm", stats["total_records"]),
        ("Điểm trung bình", avg_val),
        ("Điểm cao nhất", stats["max_mark"] if stats["max_mark"] is not None else "--"),
        ("Điểm thấp nhất", stats["min_mark"] if stats["min_mark"] is not None else "--"),
        ("Số lượng đạt (≥ 5.0)", f"{stats['passed_count']} ({stats['passed_percent']:.1f}%)"),
        ("Số lượng bị cấm thi", f"{stats['banned_count']} ({stats['banned_percent']:.1f}%)"),
    ]
    for offset, (k, v) in enumerate(kpi_rows, 4):
        c1 = ws1.cell(offset, 1, k)
        c2 = ws1.cell(offset, 2, v)
        c1.border = _CELL_BORDER
        c2.border = _CELL_BORDER
        if offset == 4:
            for c in (c1, c2):
                c.fill = PatternFill("solid", fgColor="1E3A8A")
                c.font = Font(name="Segoe UI", size=10, bold=True, color="FFFFFF")
                c.alignment = Alignment(horizontal="center", vertical="center")
        else:
            c1.font = Font(name="Segoe UI", size=10, bold=True, color="334155")
            c2.font = Font(name="Segoe UI", size=10, color="0F172A")
            c2.alignment = Alignment(horizontal="center", vertical="center")
            if "cấm thi" in k.lower():
                c1.fill = PatternFill("solid", fgColor="FEE2E2")
                c2.fill = PatternFill("solid", fgColor="FEE2E2")
                c1.font = Font(name="Segoe UI", size=10, bold=True, color="991B1B")
                c2.font = Font(name="Segoe UI", size=10, bold=True, color="991B1B")

    # Bảng phân phối điểm
    dist_start = 15
    dist_headers = ["Mức điểm", "Xếp loại", "Số lượng", "Tỷ lệ (%)"]
    for col_idx, h in enumerate(dist_headers, 1):
        c = ws1.cell(dist_start, col_idx, h)
        c.fill = PatternFill("solid", fgColor="1E3A8A")
        c.font = Font(name="Segoe UI", size=10, bold=True, color="FFFFFF")
        c.alignment = Alignment(horizontal="center", vertical="center")
        c.border = _CELL_BORDER

    for i, b in enumerate(stats["bins"], 1):
        r_idx = dist_start + i
        vals = [b["range"], b["label"], b["count"], f"{b['percent']:.1f}%"]
        for col_idx, val in enumerate(vals, 1):
            c = ws1.cell(r_idx, col_idx, val)
            c.font = Font(name="Segoe UI", size=10, color="0F172A")
            c.border = _CELL_BORDER
            c.alignment = Alignment(horizontal="center" if col_idx != 2 else "left", vertical="center")

    ws1.column_dimensions["A"].width = 34
    ws1.column_dimensions["B"].width = 22
    ws1.column_dimensions["C"].width = 14
    ws1.column_dimensions["D"].width = 14

    # Nhúng ảnh biểu đồ cột từ matplotlib
    if chart_png_bytes:
        img = XLImage(io.BytesIO(chart_png_bytes))
        img.width = 620
        img.height = 370
        ws1.add_image(img, "F4")

    # Sheet 2: Danh sách điểm chi tiết
    ws2 = wb.create_sheet(title="Danh sách điểm")
    _write_grade_sheet(
        ws2,
        grade_headers,
        grade_rows,
        title="DANH SÁCH ĐIỂM THI CHI TIẾT",
        subtitle=f"Phạm vi: {stats['subject_label']}",
    )

    wb.save(path)
