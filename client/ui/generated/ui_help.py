# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'help.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QDialog, QHBoxLayout, QLabel,
    QPushButton, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)

class Ui_HelpDialog(object):
    def setupUi(self, HelpDialog):
        if not HelpDialog.objectName():
            HelpDialog.setObjectName(u"HelpDialog")
        HelpDialog.resize(540, 330)
        self.helpLayout = QVBoxLayout(HelpDialog)
        self.helpLayout.setSpacing(14)
        self.helpLayout.setObjectName(u"helpLayout")
        self.helpLayout.setContentsMargins(24, 20, 24, 20)
        self.heading = QLabel(HelpDialog)
        self.heading.setObjectName(u"heading")

        self.helpLayout.addWidget(self.heading)

        self.instructions = QLabel(HelpDialog)
        self.instructions.setObjectName(u"instructions")
        self.instructions.setWordWrap(True)

        self.helpLayout.addWidget(self.instructions)

        self.footerRow = QHBoxLayout()
        self.footerRow.setObjectName(u"footerRow")
        self.sp = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.footerRow.addItem(self.sp)

        self.closeButton = QPushButton(HelpDialog)
        self.closeButton.setObjectName(u"closeButton")

        self.footerRow.addWidget(self.closeButton)


        self.helpLayout.addLayout(self.footerRow)


        self.retranslateUi(HelpDialog)

        QMetaObject.connectSlotsByName(HelpDialog)
    # setupUi

    def retranslateUi(self, HelpDialog):
        HelpDialog.setWindowTitle(QCoreApplication.translate("HelpDialog", u"H\u01b0\u1edbng d\u1eabn s\u1eed d\u1ee5ng EMS", None))
        self.heading.setText(QCoreApplication.translate("HelpDialog", u"H\u01b0\u1edbng d\u1eabn s\u1eed d\u1ee5ng h\u1ec7 th\u1ed1ng EMS", None))
        self.instructions.setText(QCoreApplication.translate("HelpDialog", u"\u2022 K\u1ebft n\u1ed1i tr\u1ef1c ti\u1ebfp: M\u1ecdi thao t\u00e1c th\u00eam, s\u1eeda, x\u00f3a \u0111\u1ec1u \u0111\u1ed3ng b\u1ed9 ngay v\u1edbi c\u01a1 s\u1edf d\u1eef li\u1ec7u MariaDB th\u00f4ng qua FastAPI backend (c\u1ea5u h\u00ecnh API_BASE_URL trong t\u1ec7p .env).\n"
"\u2022 Qu\u1ea3n l\u00fd & Nh\u1eadp \u0111i\u1ec3m: H\u1ed7 tr\u1ee3 th\u00eam, s\u1eeda \u0111i\u1ec3m thi, \u0111\u00e1nh d\u1ea5u C\u1ea5m thi (t\u1ef1 \u0111\u1ed9ng b\u00f4i \u0111\u1ecf c\u1ea3 d\u00f2ng). T\u00ecm ki\u1ebfm tr\u1ef1c ti\u1ebfp theo M\u00e3 SV, H\u1ecd t\u00ean, M\u00e3 m\u00f4n ho\u1eb7c T\u00ean m\u00f4n h\u1ecdc ngay tr\u00ean c\u00f9ng tab.\n"
"\u2022 Ph\u00e2n quy\u1ec1n:\n"
"  - Admin: To\u00e0n quy\u1ec1n CRUD \u0111i\u1ec3m thi (g\u1ed3m X\u00f3a), qu\u1ea3n l\u00fd Sinh vi\u00ean, M\u00f4n h\u1ecdc, T\u00e0i kho\u1ea3n v\u00e0 ph\u00e2n c\u00f4ng m\u00f4n h\u1ecdc cho Gi\u1ea3ng vi\u00ean.\n"
"  - Gi\u1ea3ng vi\u00ean: \u0110\u0103ng k\u00fd tr\u1ef1c ti\u1ebfp t\u1ea1i m\u00e0n h\u00ecnh \u0111\u0103"
                        "ng nh\u1eadp; ch\u1ec9 \u0111\u01b0\u1ee3c xem, nh\u1eadp/s\u1eeda \u0111i\u1ec3m v\u00e0 xem b\u00e1o c\u00e1o cho c\u00e1c m\u00f4n h\u1ecdc \u0111\u01b0\u1ee3c Admin ph\u00e2n c\u00f4ng.\n"
"\u2022 S\u1eafp x\u1ebfp: Nh\u1ea5n tr\u1ef1c ti\u1ebfp v\u00e0o ti\u00eau \u0111\u1ec1 t\u1eebng c\u1ed9t \u0111\u1ec3 s\u1eafp x\u1ebfp t\u0103ng d\u1ea7n / gi\u1ea3m d\u1ea7n tr\u00ean to\u00e0n b\u1ed9 d\u1eef li\u1ec7u.\n"
"\u2022 Th\u1ed1ng k\u00ea & B\u00e1o c\u00e1o: Xem t\u1ed5ng s\u1ed1 sinh vi\u00ean, t\u1ef7 l\u1ec7 \u0111\u1ea1t, s\u1ed1 SV c\u1ea5m thi v\u00e0 bi\u1ec3u \u0111\u1ed3 c\u1ed9t ph\u00e2n ph\u1ed1i \u0111i\u1ec3m theo t\u1eebng m\u00f4n; xu\u1ea5t PDF v\u00e0 Excel (.xlsx).", None))
        self.closeButton.setText(QCoreApplication.translate("HelpDialog", u"\u0110\u00f3ng", None))
        self.closeButton.setProperty(u"variant", QCoreApplication.translate("HelpDialog", u"primary", None))
    # retranslateUi

