import sys

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QFont, QPalette
from PySide6.QtWidgets import QApplication

from api import ApiClient
from ui.styles import APP_STYLE
from ui.window import Window


def _apply_light_palette(app: QApplication) -> None:
    """Cố định bảng màu sáng để tránh Windows Dark Mode làm chữ trắng trên nền trắng."""
    hints = app.styleHints()
    if hasattr(hints, "setColorScheme"):
        hints.setColorScheme(Qt.ColorScheme.Light)

    palette = QPalette()
    palette.setColor(QPalette.Window, QColor("#F1F5F9"))
    palette.setColor(QPalette.WindowText, QColor("#0F172A"))
    palette.setColor(QPalette.Base, QColor("#FFFFFF"))
    palette.setColor(QPalette.AlternateBase, QColor("#F8FAFC"))
    palette.setColor(QPalette.Text, QColor("#0F172A"))
    palette.setColor(QPalette.PlaceholderText, QColor("#94A3B8"))
    palette.setColor(QPalette.Button, QColor("#FFFFFF"))
    palette.setColor(QPalette.ButtonText, QColor("#0F172A"))
    palette.setColor(QPalette.Highlight, QColor("#2563EB"))
    palette.setColor(QPalette.HighlightedText, QColor("#FFFFFF"))
    app.setPalette(palette)


def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    _apply_light_palette(app)
    app.setFont(QFont("Segoe UI", 10))
    app.setStyleSheet(APP_STYLE)
    window = Window(ApiClient())
    if window.login():
        return app.exec()
    return 0


if __name__ == "__main__":
    sys.exit(main())
