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
from PySide6.QtWidgets import (QApplication, QDialog, QLabel, QPushButton,
    QSizePolicy, QVBoxLayout, QWidget)

class Ui_HelpDialog(object):
    def setupUi(self, HelpDialog):
        if not HelpDialog.objectName():
            HelpDialog.setObjectName(u"HelpDialog")
        self.helpLayout = QVBoxLayout(HelpDialog)
        self.helpLayout.setObjectName(u"helpLayout")
        self.instructions = QLabel(HelpDialog)
        self.instructions.setObjectName(u"instructions")

        self.helpLayout.addWidget(self.instructions)

        self.closeButton = QPushButton(HelpDialog)
        self.closeButton.setObjectName(u"closeButton")

        self.helpLayout.addWidget(self.closeButton)


        self.retranslateUi(HelpDialog)

        QMetaObject.connectSlotsByName(HelpDialog)
    # setupUi

    def retranslateUi(self, HelpDialog):
        HelpDialog.setWindowTitle(QCoreApplication.translate("HelpDialog", u"H\u01b0\u1edbng d\u1eabn", None))
        self.instructions.setText(QCoreApplication.translate("HelpDialog", u"Th\u00eam m\u00f4n, ca thi v\u00e0 sinh vi\u00ean tr\u01b0\u1edbc khi nh\u1eadp \u0111i\u1ec3m.\n"
"Ch\u1ecdn ca, nh\u1eadp ho\u1eb7c s\u1eeda \u0111i\u1ec3m r\u1ed3i b\u1ea5m L\u01b0u thay \u0111\u1ed5i.\n"
"Kh\u00f3a b\u1ea3ng \u0111i\u1ec3m \u00e1p d\u1ee5ng cho to\u00e0n b\u1ed9 ca thi.\n"
"Xu\u1ea5t c\u00e1c d\u00f2ng \u0111\u00e3 ch\u1ecdn ho\u1eb7c to\u00e0n b\u1ed9 k\u1ebft qu\u1ea3 \u0111ang l\u1ecdc.\n"
"\n"
"B\u1ea3n th\u1eed nghi\u1ec7m ch\u1ec9 l\u01b0u trong b\u1ed9 nh\u1edb. \u0110\u00f3ng \u1ee9ng d\u1ee5ng s\u1ebd \u0111\u1eb7t l\u1ea1i d\u1eef li\u1ec7u.", None))
        self.closeButton.setText(QCoreApplication.translate("HelpDialog", u"\u0110\u00f3ng", None))
    # retranslateUi

