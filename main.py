import sys

from PySide6.QtGui import QFont
from PySide6.QtWidgets import QApplication

from data import Demo
from ui.window import Window


def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setFont(QFont("Segoe UI", 10))
    window = Window(Demo())
    if window.login():
        return app.exec()
    return 0


if __name__ == "__main__":
    sys.exit(main())
