# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'row_actions.ui'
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QPushButton, QSizePolicy,
    QWidget)

class Ui_RowActions(object):
    def setupUi(self, RowActions):
        if not RowActions.objectName():
            RowActions.setObjectName(u"RowActions")
        self.buttons = QHBoxLayout(RowActions)
        self.buttons.setObjectName(u"buttons")
        self.buttons.setContentsMargins(4, 4, 4, 4)
        self.editButton = QPushButton(RowActions)
        self.editButton.setObjectName(u"editButton")

        self.buttons.addWidget(self.editButton)

        self.deleteButton = QPushButton(RowActions)
        self.deleteButton.setObjectName(u"deleteButton")

        self.buttons.addWidget(self.deleteButton)


        self.retranslateUi(RowActions)

        QMetaObject.connectSlotsByName(RowActions)
    # setupUi

    def retranslateUi(self, RowActions):
        self.editButton.setText(QCoreApplication.translate("RowActions", u"S\u1eeda", None))
        self.deleteButton.setText(QCoreApplication.translate("RowActions", u"X\u00f3a", None))
        pass
    # retranslateUi

