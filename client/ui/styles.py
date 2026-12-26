APP_STYLE = """
QWidget {
    color: #0F172A;
}

QMainWindow, QWidget#WindowForm {
    background-color: #FFFFFF;
    color: #0F172A;
}

QLabel {
    color: #0F172A;
    background: transparent;
}

/* ===== LEFT DARK NAVY SIDEBAR ===== */
QFrame#sidebarFrame {
    background-color: #111C33;
    border: none;
}

QLabel#brand {
    color: #FFFFFF;
    font-size: 13pt;
    font-weight: 700;
    background: transparent;
}

QFrame#sidebarDivider {
    background-color: #1E2D4A;
    max-height: 1px;
    border: none;
}

QListWidget#menu {
    background-color: transparent;
    border: none;
    outline: none;
    padding: 4px 8px;
    color: #CBD5E1;
    font-size: 10pt;
    font-weight: 500;
}

QListWidget#menu::item {
    padding: 9px 10px;
    margin: 1px 0px;
    border-radius: 4px;
    color: #CBD5E1;
}

QListWidget#menu::item:hover {
    background-color: #1C2B47;
    color: #FFFFFF;
}

QListWidget#menu::item:selected {
    background-color: #2563EB;
    color: #FFFFFF;
    font-weight: 600;
}

QFrame#userCard {
    background: transparent;
    border: none;
}

QPushButton#logoutButton {
    background-color: #243454;
    color: #E2E8F0;
    border: 1px solid #354A73;
    border-radius: 4px;
    padding: 7px 12px;
    font-weight: 600;
    font-size: 9.5pt;
}

QPushButton#logoutButton:hover {
    background-color: #2F436B;
    color: #FFFFFF;
}

/* ===== TOP HEADER BAR ===== */
QFrame#topHeader {
    background-color: #FFFFFF;
    border-bottom: 1px solid #E2E8F0;
}

QLabel#appTitle {
    color: #0F172A;
    font-size: 15pt;
    font-weight: 600;
    letter-spacing: 0.4px;
    background: transparent;
}

QLabel#headerUserLabel {
    color: #0F172A;
    font-size: 9.5pt;
    font-weight: 700;
    background: transparent;
}

QLabel#headerRoleLabel {
    color: #64748B;
    font-size: 8.5pt;
    background: transparent;
}

QPushButton#helpButton {
    background-color: #F8FAFC;
    color: #334155;
    border: 1px solid #CBD5E1;
    border-radius: 4px;
    padding: 6px 14px;
    font-weight: 600;
    font-size: 9pt;
}

QPushButton#helpButton:hover {
    background-color: #EFF6FF;
    border-color: #93C5FD;
    color: #1D4ED8;
}

QFrame#cardFrame, QFrame.card {
    background: #FFFFFF;
    border: none;
}

QLabel#emptyState {
    color: #52647A;
    font-size: 11pt;
}

QPushButton#exportButton {
    padding-right: 26px;
}

QMenu {
    background: white;
    border: 1px solid #CBD5E1;
    padding: 4px;
}
QMenu::item { padding: 7px 16px; }
QMenu::item:selected { background: #EFF6FF; color: #1D4ED8; }

QLabel.fieldLabel {
    color: #475569;
    font-size: 8.5pt;
    font-weight: 600;
    background: transparent;
}

QLabel#noticeBanner {
    background-color: #EFF6FF;
    color: #1E40AF;
    border: 1px solid #BFDBFE;
    border-radius: 4px;
    padding: 8px 12px;
    font-size: 9pt;
    font-weight: 500;
}

/* ===== INPUTS & COMBOBOXES ===== */
QLineEdit, QComboBox {
    background-color: #FFFFFF;
    color: #0F172A;
    border: 1px solid #CBD5E1;
    border-radius: 4px;
    padding: 6px 10px;
    min-height: 22px;
    font-size: 9.5pt;
}

QLineEdit:focus, QComboBox:focus {
    border: 1.5px solid #2563EB;
}

QLineEdit:disabled, QComboBox:disabled {
    background-color: #F1F5F9;
    color: #64748B;
}

QComboBox::drop-down {
    subcontrol-origin: padding;
    subcontrol-position: top right;
    width: 24px;
    border-left: none;
}

QComboBox QAbstractItemView {
    background-color: #FFFFFF;
    color: #0F172A;
    border: 1px solid #CBD5E1;
    selection-background-color: #EFF6FF;
    selection-color: #1D4ED8;
    padding: 4px;
    outline: none;
}

/* ===== ACTION BUTTONS ===== */
QPushButton {
    border-radius: 4px;
    padding: 7px 12px;
    font-size: 9.5pt;
    font-weight: 600;
    border: 1px solid #CBD5E1;
    background-color: #FFFFFF;
    color: #1E293B;
}

QPushButton:hover {
    background-color: #F8FAFC;
    border-color: #94A3B8;
}

QPushButton:disabled {
    background-color: #E2E8F0;
    color: #94A3B8;
    border-color: #E2E8F0;
}

QPushButton[variant="primary"] {
    background-color: #2563EB;
    color: #FFFFFF;
    border: 1px solid #2563EB;
}

QPushButton[variant="primary"]:hover {
    background-color: #1D4ED8;
    border-color: #1D4ED8;
}

QPushButton[variant="success"] {
    background-color: #16A34A;
    color: #FFFFFF;
    border: 1px solid #16A34A;
}

QPushButton[variant="success"]:hover {
    background-color: #15803D;
    border-color: #15803D;
}

QPushButton[variant="outline-excel"] {
    background-color: #FFFFFF;
    color: #15803D;
    border: 1px solid #CBD5E1;
}

QPushButton[variant="outline-excel"]:hover {
    background-color: #F0FDF4;
    border-color: #86EFAC;
}

QPushButton[variant="outline-pdf"] {
    background-color: #FFFFFF;
    color: #DC2626;
    border: 1px solid #CBD5E1;
}

QPushButton[variant="outline-pdf"]:hover {
    background-color: #FEF2F2;
    border-color: #FCA5A5;
}

QPushButton[variant="icon-edit"] {
    background-color: transparent;
    border: none;
    border-radius: 4px;
    padding: 4px;
    min-width: 28px;
    max-width: 28px;
    min-height: 28px;
    max-height: 28px;
}

QPushButton[variant="icon-edit"]:hover {
    background-color: #DBEAFE;
}

QPushButton[variant="icon-delete"] {
    background-color: transparent;
    border: none;
    border-radius: 4px;
    padding: 4px;
    min-width: 28px;
    max-width: 28px;
    min-height: 28px;
    max-height: 28px;
}

QPushButton[variant="icon-delete"]:hover {
    background-color: #FECACA;
}

/* ===== PAGINATION BUTTONS ===== */
QPushButton[variant="page"] {
    background-color: transparent;
    color: #475569;
    border: 1px solid transparent;
    border-radius: 4px;
    padding: 4px 10px;
    min-width: 28px;
    font-weight: 500;
}

QPushButton[variant="page"]:hover {
    background-color: #FFFFFF;
    color: #0F172A;
}

QPushButton[variant="page"]:disabled {
    background-color: transparent;
    color: #CBD5E1;
    border-color: transparent;
}

QPushButton[variant="page-active"] {
    background-color: #EFF6FF;
    color: #2563EB;
    border: 1px solid #BFDBFE;
    border-radius: 4px;
    padding: 4px 10px;
    min-width: 28px;
    font-weight: 700;
}

/* ===== TABLE STYLING ===== */
/* Lưu ý: không dùng ::item QSS trên recordsTable để RowHighlightDelegate tô đỏ full dòng Cấm thi sắc nét */
QTableWidget#recordsTable, QTableWidget#summaryTable {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 4px;
    gridline-color: #E2E8F0;
    selection-background-color: #DBEAFE;
    selection-color: #0F172A;
    outline: none;
    font-size: 9.5pt;
}

QHeaderView::section {
    background-color: #F8FAFC;
    color: #334155;
    font-weight: 700;
    font-size: 9pt;
    padding: 8px 6px;
    border: none;
    border-bottom: 1.5px solid #E2E8F0;
    border-right: 1px solid #F1F5F9;
}

QHeaderView::section:hover {
    background-color: #EFF6FF;
    color: #1D4ED8;
}

/* ===== CHECKBOX ===== */
QCheckBox {
    spacing: 7px;
    color: #334155;
    font-size: 9.5pt;
    background: transparent;
}

QCheckBox::indicator {
    width: 17px;
    height: 17px;
    border: 1.5px solid #CBD5E1;
    border-radius: 4px;
    background-color: #FFFFFF;
}

QCheckBox::indicator:hover {
    border-color: #2563EB;
}

QCheckBox::indicator:checked {
    background-color: #2563EB;
    border-color: #2563EB;
}

/* ===== KPI CARDS (STATISTICS) ===== */
QFrame.kpiCard {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 4px;
    padding: 12px 16px;
}

QFrame.kpiCardRed {
    background-color: #FEF2F2;
    border: 1px solid #FECACA;
    border-radius: 4px;
    padding: 12px 16px;
}

QLabel.kpiTitle {
    color: #64748B;
    font-size: 8.5pt;
    font-weight: 600;
    background: transparent;
}

QLabel.kpiValue {
    color: #0F172A;
    font-size: 18pt;
    font-weight: 600;
    background: transparent;
}

QLabel.kpiValueBlue {
    color: #2563EB;
    font-size: 18pt;
    font-weight: 600;
    background: transparent;
}

QLabel.kpiValueGreen {
    color: #16A34A;
    font-size: 18pt;
    font-weight: 600;
    background: transparent;
}

QLabel.kpiValueRed {
    color: #DC2626;
    font-size: 18pt;
    font-weight: 600;
    background: transparent;
}

QLabel.kpiSub {
    color: #64748B;
    font-size: 8.5pt;
    background: transparent;
}

/* ===== DIALOGS ===== */
QDialog, QMessageBox {
    background-color: #FFFFFF;
    color: #0F172A;
}

QDialog QLabel, QMessageBox QLabel {
    color: #1E293B;
    background: transparent;
}

QLabel#heading {
    color: #0F172A;
    font-size: 14pt;
    font-weight: 700;
    background: transparent;
}

QLabel#hintLabel {
    color: #64748B;
    font-size: 9pt;
    background: transparent;
}

QLabel#errorLabel {
    color: #DC2626;
    font-size: 9pt;
    font-weight: 600;
    background: transparent;
}

QLabel#countLabel {
    color: #64748B;
    font-size: 9pt;
    background: transparent;
}
"""
